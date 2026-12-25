"""Parametric journal illustration of the laboratory hybrid-simulation rig.

Run with Blender 4.5:
  blender.exe -b --python build_setup_render.py -- --quality test
  blender.exe -b --python build_setup_render.py -- --quality final
All dimensions are in metres. Estimated from the supplied CAD views and photos,
not fabrication drawings. Only the blue-gray specimen is rendered.
"""
from pathlib import Path
import argparse
import bpy
import json
import math
import sys
import subprocess
import time
from mathutils import Vector

# -------------------------- PARAMETERS (metres) --------------------------
COLUMN_HEIGHT = 1.000
COLUMN_DEPTH = 0.210             # I section depth in the loading direction X
COLUMN_FLANGE_WIDTH = 0.210
COLUMN_FLANGE_THICKNESS = 0.014
COLUMN_WEB_THICKNESS = 0.009
COLUMN_BASE_SIZE = (0.290, 0.310, 0.022)
SPECIMEN_BLOCK_CENTER_X = 0.900
COLUMN_X = SPECIMEN_BLOCK_CENTER_X
ASSEMBLY_SHIFT_X = COLUMN_X - 0.680  # Move the complete load train with the column.
SPECIMEN_BLOCK_SIZE = (0.850, 1.080, 0.290)
SPECIMEN_TOE_WIDTH = 0.180
SPECIMEN_TOE_HEIGHT = 0.110
SPECIMEN_ANCHOR_RADIUS = 0.008
SPECIMEN_ANCHOR_PITCH_X = 0.130
SPECIMEN_ANCHOR_PITCH_Y = 0.235
REACTION_BLOCK_CENTER_X = -1.010 + ASSEMBLY_SHIFT_X
REACTION_BLOCK_SIZE = (1.160, 1.180, 0.570)
REACTION_BASE_SIZE = (1.040, 1.050, 0.028)
REACTION_FACE_X = -0.600 + ASSEMBLY_SHIFT_X
REACTION_FACE_WIDTH = 0.900
REACTION_FACE_HEIGHT = 0.810
REACTION_FACE_THICKNESS = 0.038
REACTION_RIB_THICKNESS = 0.024
REACTION_RIB_DEPTH = 0.750
REACTION_RIB_TOP_LAND = 0.210
REACTION_RIB_Y = (-0.350, -0.115, 0.115, 0.350)
ACTUATOR_AXIS_BELOW_COLUMN_TOP = 0.125
ACTUATOR_BODY_RADIUS = 0.058
ACTUATOR_ROD_RADIUS = 0.026
ACTUATOR_BODY_X_RANGE = (-0.395 + ASSEMBLY_SHIFT_X, 0.085 + ASSEMBLY_SHIFT_X)
ACTUATOR_TIE_ROD_RADIUS = 0.006
ACTUATOR_TIE_ROD_OFFSET = 0.054
ACTUATOR_HEAD_SIZE = (0.105, 0.170, 0.175)
LOAD_CELL_CENTER_X = 0.325 + ASSEMBLY_SHIFT_X
LOAD_CELL_RADIUS = 0.063
LOAD_CELL_LENGTH = 0.075
HOLD_DOWN_BEAM_X_RANGE = (0.120, 1.670)
HOLD_DOWN_BEAM_Y = (-0.465, 0.465)
HOLD_DOWN_BEAM_DEPTH = 0.105
HOLD_DOWN_CHANNEL_WIDTH = 0.044
HOLD_DOWN_CHANNEL_GAP = 0.015
HOLD_DOWN_CHANNEL_THICKNESS = 0.006
HOLD_DOWN_ROD_X = (0.245, 1.405)
HOLD_DOWN_ROD_RADIUS = 0.012
HOLD_DOWN_ROD_TOP = 0.635
REACTION_ANCHOR_RADIUS = 0.014
FLOOR_SIZE = (3.530, 1.580, 0.095)
FLOOR_CENTER_X = 0.050
FLOOR_HOLE_RADIUS = 0.016
CAMERA_DIRECTION = (4.8, -6.4, 4.7)
CAMERA_MARGIN = 1.065
TEST_RESOLUTION = (1500, 1000)
FINAL_RESOLUTION = (6000, 4000)
TEST_SAMPLES = 32
FINAL_SAMPLES = 160
FINAL_NOISE_THRESHOLD = 0.012
RENDER_SEED = 18
COLUMN_BLUE_HEX = '587D9B'

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'output'
OUT.mkdir(exist_ok=True)
args_list = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
parser = argparse.ArgumentParser()
parser.add_argument('--quality', choices=['test', 'detail', 'final'], default='test')
parser.add_argument('--variant', choices=['blue'], default='blue')
args = parser.parse_args(args_list)
start_time = time.perf_counter()
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
for datablocks in (bpy.data.materials, bpy.data.curves, bpy.data.meshes, bpy.data.cameras, bpy.data.lights):
    for item in list(datablocks):
        if item.users == 0:
            datablocks.remove(item)

# -------------------------- materials --------------------------
def linear_hex(h):
    rgb = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple(c / 12.92 if c < 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb) + (1,)

def material(name, h, metallic=0, roughness=.5):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bs = mat.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value = linear_hex(h)
    bs.inputs['Metallic'].default_value = metallic
    bs.inputs['Roughness'].default_value = roughness
    mat.diffuse_color = linear_hex(h)
    return mat

column_mat = material('Specimen blue-gray steel', COLUMN_BLUE_HEX, .32, .38)
reaction_mat = material('Reaction fixture painted graphite steel', '414946', .30, .46)
beam_mat = material('Hold-down channels galvanized steel', '747F81', .55, .43)
actuator_mat = material('Actuator black oxide', '242B2D', .48, .34)
black_mat = material('Fasteners dark steel', '343C40', .65, .36)
chrome_mat = material('Piston rod satin chromium', 'BFC8CA', .87, .22)
bolt_mat = material('Steel fasteners and threaded rods', '8E9699', .72, .33)
valve_mat = material('Valve aluminium', 'A8AFB0', .65, .35)
grout_mat = material('Grout under specimen plate', 'B6B6AC', 0, .9)
concrete_mat = material('Warm cast concrete - aggregate and pores', 'B5B0A5', 0, .88)
floor_mat = material('Warm strong-floor concrete - aggregate and pores', 'BBB7AE', 0, .9)

# Object coordinates are metres (mesh scale is applied), not normalized bounds.
# Thus an 8 mm pore field stays the same size on the blocks, toe and floor.
for mat, color_a, color_b in ((concrete_mat, 'A29D92', 'C2BDB2'), (floor_mat, 'ACA79D', 'C5C0B7')):
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    bs = nodes.get('Principled BSDF')
    coords = nodes.new('ShaderNodeTexCoord')

    def noise(name, scale, detail):
        node = nodes.new('ShaderNodeTexNoise')
        node.label = name
        node.inputs['Scale'].default_value = scale
        node.inputs['Detail'].default_value = detail
        links.new(coords.outputs['Object'], node.inputs['Vector'])
        return node.outputs['Fac']

    def ramp(name, source, stops):
        node = nodes.new('ShaderNodeValToRGB')
        node.label = name
        for i, (position, color) in enumerate(stops):
            element = node.color_ramp.elements[i] if i < 2 else node.color_ramp.elements.new(position)
            element.position = position
            element.color = linear_hex(color)
        links.new(source, node.inputs['Fac'])
        return node.outputs['Color']

    def mix(name, factor, a, b):
        node = nodes.new('ShaderNodeMixRGB')
        node.label = name
        if isinstance(factor, float):
            node.inputs[0].default_value = factor
        else:
            links.new(factor, node.inputs[0])
        links.new(a, node.inputs[1])
        if isinstance(b, str):
            node.inputs[2].default_value = linear_hex(b)
        else:
            links.new(b, node.inputs[2])
        return node.outputs[0]

    mottling = ramp('Subtle cement tone, roughly 80-200 mm', noise('Cement mottling', 9, 3),
                    [(.22, color_a), (.78, color_b)])
    grain = noise('Fine aggregate, roughly 1-4 mm', 260, 2)
    aggregate = ramp('Restrained pale and dark mineral flecks', grain,
                     [(.28, '77736B'), (.43, 'A7A297'), (.56, 'C5C0B6'), (.72, 'D5D0C6')])
    cement = mix('Aggregate in cement paste', .38, mottling, aggregate)
    pores = nodes.new('ShaderNodeTexVoronoi')
    pores.label = 'Sparse 1-3 mm cast air pores, 8 mm cell spacing'
    pores.inputs['Scale'].default_value = 125
    links.new(coords.outputs['Object'], pores.inputs['Vector'])
    mask = ramp('Soft pore rims', pores.outputs['Distance'], [(.08, 'D0D0D0'), (.19, '000000')])
    links.new(mix('Pore interiors', mask, cement, '6D685F'), bs.inputs['Base Color'])
    bs.inputs['Specular IOR Level'].default_value = .25
    fine_bump = nodes.new('ShaderNodeBump')
    fine_bump.label = 'Submillimetre cement grain relief'
    fine_bump.inputs['Strength'].default_value = .32
    fine_bump.inputs['Distance'].default_value = .00065
    links.new(grain, fine_bump.inputs['Height'])
    pore_bump = nodes.new('ShaderNodeBump')
    pore_bump.label = 'Shallow recessed pores'
    pore_bump.invert = True
    pore_bump.inputs['Strength'].default_value = .55
    pore_bump.inputs['Distance'].default_value = .0013
    links.new(mask, pore_bump.inputs['Height'])
    links.new(fine_bump.outputs['Normal'], pore_bump.inputs['Normal'])
    links.new(pore_bump.outputs['Normal'], bs.inputs['Normal'])

# -------------------------- geometry helpers --------------------------
def finish(obj, name, mat, bevel=0, smooth=False):
    obj.name = name
    if mat:
        obj.data.materials.append(mat)
    if bevel:
        mod = obj.modifiers.new('Small machined edge radius', 'BEVEL')
        mod.width = bevel
        mod.segments = 3
    if smooth:
        for poly in obj.data.polygons:
            poly.use_smooth = len(poly.vertices) == 4
    if bevel:
        mod = obj.modifiers.new('Weighted corner normals', 'WEIGHTED_NORMAL')
        mod.keep_sharp = True
    return obj

def box(name, loc, size, mat, bevel=.001):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    obj = bpy.context.object
    obj.dimensions = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return finish(obj, name, mat, bevel)

def cyl(name, a, b, radius, mat, vertices=64, bevel=.0005):
    a, b = Vector(a), Vector(b)
    delta = b - a
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=delta.length, location=(a+b)/2)
    obj = bpy.context.object
    obj.rotation_mode = 'QUATERNION'
    obj.rotation_quaternion = delta.to_track_quat('Z', 'Y')
    return finish(obj, name, mat, bevel, vertices > 8)

def zcyl(name, x, y, z, radius, height, mat, vertices=64):
    return cyl(name, (x,y,z-height/2), (x,y,z+height/2), radius, mat, vertices)

def xcyl(name, x0, x1, y, z, radius, mat, vertices=64):
    return cyl(name, (x0,y,z), (x1,y,z), radius, mat, vertices)

def prism_y(name, profile, yc, thickness, mat, bevel=.001):
    # Profile is a counterclockwise polygon in X/Z.
    n = len(profile)
    verts = [(x,yc-thickness/2,z) for x,z in profile] + [(x,yc+thickness/2,z) for x,z in profile]
    faces = [tuple(reversed(range(n))), tuple(range(n, 2*n))]
    faces += [(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return finish(obj, name, mat, bevel)

def cut(obj, cutter):
    bpy.context.view_layer.objects.active = obj
    mod = obj.modifiers.new('Machined opening', 'BOOLEAN')
    mod.operation = 'DIFFERENCE'
    mod.object = cutter
    bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.data.objects.remove(cutter, do_unlink=True)

def thread(name, x, y, z0, z1, radius, pitch=.003):
    # True shallow helical thread along the exposed length.
    turns = (z1-z0) / pitch
    steps = max(8, int(turns * 16))
    curve = bpy.data.curves.new(name, 'CURVE')
    curve.dimensions = '3D'
    curve.resolution_u = 1
    curve.bevel_depth = .00065
    curve.bevel_resolution = 1
    spline = curve.splines.new('POLY')
    spline.points.add(steps)
    for i,p in enumerate(spline.points):
        t = i / steps
        phi = t * turns * 2 * math.pi
        p.co = (x + radius*math.cos(phi), y+radius*math.sin(phi), z0+t*(z1-z0), 1)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(bolt_mat)
    return obj

def nut_stack(name, x, y, surface, radius, square=False):
    if square:
        box(name+' bearing plate', (x,y,surface+.006), (radius*5.5,radius*5.5,.012), bolt_mat)
        surface += .012
    zcyl(name+' washer', x,y,surface+.002, radius*1.65,.004,bolt_mat)
    zcyl(name+' hex nut', x,y,surface+.004+radius*.56, radius*1.58,radius*1.12,black_mat,6)

def vertical_anchor(name,x,y,z0,z1,r,top_surface,bottom_surface=None):
    zcyl(name+' shank',x,y,(z0+z1)/2,r,z1-z0,bolt_mat)
    thread(name+' exposed thread',x,y,max(z0,top_surface+.015),z1,r)
    nut_stack(name+' upper',x,y,top_surface,r,True)
    if bottom_surface is not None:
        nut_stack(name+' lower',x,y,bottom_surface,r,True)

def small_bolt_x(name,x,y,z,r=.004):
    xcyl(name+' washer',x-.001,x+.001,y,z,r*1.6,bolt_mat,32)
    xcyl(name+' hex',x+.001,x+.007,y,z,r*1.45,black_mat,6)

def channel_x(name,xc,yc,zc,length):
    h = HOLD_DOWN_BEAM_DEPTH
    w = HOLD_DOWN_CHANNEL_WIDTH
    t = HOLD_DOWN_CHANNEL_THICKNESS
    gap = HOLD_DOWN_CHANNEL_GAP
    # Two channels, webs toward each other, with a gap for the tie rod.
    for sign in (-1,1):
        yy = yc + sign*(gap/2+w/2)
        box(name+' top flange', (xc,yy,zc+h/2-t/2), (length,w,t),beam_mat)
        box(name+' bottom flange', (xc,yy,zc-h/2+t/2), (length,w,t),beam_mat)
        box(name+' web', (xc,yc+sign*(gap/2+t/2),zc), (length,t,h-2*t),beam_mat)

# -------------------------- strong floor and concrete blocks --------------------------
floor = box('Strong floor cropped slab',(FLOOR_CENTER_X,0,-FLOOR_SIZE[2]/2),FLOOR_SIZE,floor_mat,.005)
# Sparse genuine sockets in the exposed floor, not painted dots.
for xx,yy in [(-1.55,-.66),(-.75,-.66),(-.15,-.66),(.65,-.66),(1.45,-.66),(-1.55,.66),(-.15,.66),(.65,.66),(1.45,.66)]:
    cutter = zcyl('Socket cutter',xx,yy,-.017,FLOOR_HOLE_RADIUS,.05,None,32)
    cut(floor,cutter)
    zcyl('Recess dark interior',xx,yy,-.041,FLOOR_HOLE_RADIUS*.96,.002,black_mat,32)

bh = SPECIMEN_BLOCK_SIZE[2]
box('Specimen concrete block',(SPECIMEN_BLOCK_CENTER_X,0,bh/2),SPECIMEN_BLOCK_SIZE,concrete_mat,.003)
toe_x = SPECIMEN_BLOCK_CENTER_X+SPECIMEN_BLOCK_SIZE[0]/2+SPECIMEN_TOE_WIDTH/2
box('Stepped concrete anchoring toe',(toe_x,0,SPECIMEN_TOE_HEIGHT/2),(SPECIMEN_TOE_WIDTH,SPECIMEN_BLOCK_SIZE[1],SPECIMEN_TOE_HEIGHT),concrete_mat,.002)
rh = REACTION_BLOCK_SIZE[2]
box('Reaction concrete block',(REACTION_BLOCK_CENTER_X,0,rh/2),REACTION_BLOCK_SIZE,concrete_mat,.004)

# -------------------------- column with four base anchors --------------------------
grout_t = .004
base_t = COLUMN_BASE_SIZE[2]
box('Thin grout bed',(COLUMN_X,0,bh+grout_t/2),(COLUMN_BASE_SIZE[0]+.006,COLUMN_BASE_SIZE[1]+.006,grout_t),grout_mat,.001)
base = box('Specimen base plate',(COLUMN_X,0,bh+grout_t+base_t/2),COLUMN_BASE_SIZE,column_mat,.0015)
col_bottom = bh+grout_t+base_t
col_top = col_bottom+COLUMN_HEIGHT
axis_z = col_top-ACTUATOR_AXIS_BELOW_COLUMN_TOP
for sign in (-1,1):
    box('Specimen flange '+str(sign),(COLUMN_X+sign*(COLUMN_DEPTH-COLUMN_FLANGE_THICKNESS)/2,0,col_bottom+COLUMN_HEIGHT/2),(COLUMN_FLANGE_THICKNESS,COLUMN_FLANGE_WIDTH,COLUMN_HEIGHT),column_mat,.001)
box('Specimen continuous web',(COLUMN_X,0,col_bottom+COLUMN_HEIGHT/2),(COLUMN_DEPTH-2*COLUMN_FLANGE_THICKNESS,COLUMN_WEB_THICKNESS,COLUMN_HEIGHT),column_mat,.0007)
# Modest continuous fillet welds at the base and web/flange intersections.
for sign in (-1,1):
    box('Base weld flange toe',(COLUMN_X+sign*COLUMN_DEPTH/2,0,col_bottom+.0015),(.003,COLUMN_FLANGE_WIDTH,.003),column_mat,.001)
    for yy in (-COLUMN_WEB_THICKNESS/2,COLUMN_WEB_THICKNESS/2):
        box('Web root weld',(COLUMN_X+sign*(COLUMN_DEPTH/2-COLUMN_FLANGE_THICKNESS),yy,col_bottom+COLUMN_HEIGHT/2),(.003,.003,COLUMN_HEIGHT),column_mat,.001)
for xx in (-1,1):
    for yy in (-1,1):
        x = COLUMN_X+xx*SPECIMEN_ANCHOR_PITCH_X/2
        y = yy*SPECIMEN_ANCHOR_PITCH_Y/2
        anchor_z0, anchor_z1 = bh-.006, col_bottom+.053
        zcyl('Specimen anchor shank',x,y,(anchor_z0+anchor_z1)/2,SPECIMEN_ANCHOR_RADIUS,anchor_z1-anchor_z0,bolt_mat)
        nut_stack('Specimen anchor',x,y,col_bottom,SPECIMEN_ANCHOR_RADIUS)
        thread('Specimen anchor thread',x,y,col_bottom+.015,col_bottom+.052,SPECIMEN_ANCHOR_RADIUS,.0025)

# -------------------------- hold-down beams, rods and floor restraint --------------------------
beam_z = bh+HOLD_DOWN_BEAM_DEPTH/2+.003
for yy in HOLD_DOWN_BEAM_Y:
    xa,xb = HOLD_DOWN_BEAM_X_RANGE
    channel_x('Paired hold-down channels',(xa+xb)/2,yy,beam_z,xb-xa)
    for xx in HOLD_DOWN_ROD_X:
        lower = .022 if xx < SPECIMEN_BLOCK_CENTER_X else SPECIMEN_TOE_HEIGHT
        if xx < SPECIMEN_BLOCK_CENTER_X:
            box('Floor anchorage sole plate',(xx,yy,.011),(.180,.200,.022),reaction_mat,.002)
        # Broad saddle spans both channels and transfers the nut force.
        top = beam_z+HOLD_DOWN_BEAM_DEPTH/2
        box('Hold-down saddle',(xx,yy,top+.008),(.100,.140,.016),beam_mat,.001)
        vertical_anchor('Hold-down rod',xx,yy,lower,HOLD_DOWN_ROD_TOP,HOLD_DOWN_ROD_RADIUS,top+.016,lower)
# Low thrust stop against the left face of the specimen block, visible in CAD.
stop_x = SPECIMEN_BLOCK_CENTER_X-SPECIMEN_BLOCK_SIZE[0]/2
box('Thrust restraint sole plate',(stop_x-.13,0,.012),(.265,.780,.024),reaction_mat,.002)
box('Thrust restraint upright',(stop_x-.012,0,.121),(.024,.780,.218),reaction_mat,.001)
for yy in (-.28,0,.28):
    prism_y('Thrust restraint gusset',[(stop_x-.255,.024),(stop_x-.024,.024),(stop_x-.024,.215)],yy,.016,reaction_mat)

# -------------------------- ribbed reaction fixture --------------------------
rbase_z = rh+REACTION_BASE_SIZE[2]/2
box('Reaction fixture sole plate',(REACTION_BLOCK_CENTER_X,0,rbase_z),REACTION_BASE_SIZE,reaction_mat,.002)
plate_bottom = rh+REACTION_BASE_SIZE[2]
face = box('Reaction upright plate',(REACTION_FACE_X,0,plate_bottom+REACTION_FACE_HEIGHT/2),(REACTION_FACE_THICKNESS,REACTION_FACE_WIDTH,REACTION_FACE_HEIGHT),reaction_mat,.008)
# Vertical adjustment slot visible beneath the rear clevis.
slot_bottom, slot_top = plate_bottom+.155, axis_z+.045
cut(face, box('Slot cutter',(REACTION_FACE_X,0,(slot_bottom+slot_top)/2),(.10,.028,slot_top-slot_bottom),None,0))
for zz in (slot_bottom,slot_top):
    cut(face, xcyl('Slot round end',REACTION_FACE_X-.06,REACTION_FACE_X+.06,0,zz,.014,None,32))
for yy in REACTION_RIB_Y:
    prism_y('Reaction tapered stiffener',[(REACTION_FACE_X-REACTION_RIB_DEPTH,plate_bottom),(REACTION_FACE_X-REACTION_FACE_THICKNESS/2,plate_bottom),(REACTION_FACE_X-REACTION_FACE_THICKNESS/2,plate_bottom+REACTION_FACE_HEIGHT-.045),(REACTION_FACE_X-REACTION_RIB_TOP_LAND,plate_bottom+REACTION_FACE_HEIGHT-.045)],yy,REACTION_RIB_THICKNESS,reaction_mat,.0015)
for xx in (REACTION_BLOCK_CENTER_X-.425,REACTION_BLOCK_CENTER_X+.425):
    for yy in (-.445,.445):
        vertical_anchor('Reaction base anchor',xx,yy,rh,rh+.152,REACTION_ANCHOR_RADIUS,plate_bottom)

# -------------------------- actuator, clevises and load cell --------------------------
# Clevis pin axes are transverse (Y), matching the photographs.
def clevis(name,xmount,xpin,z):
    direction = 1 if xpin>xmount else -1
    r = .038
    for yy in (-.037,.037):
        # Straight mounting back and a half-round ear around the transverse pin.
        profile=[(xmount,z-r),(xpin,z-r)]
        profile += [(xpin+direction*r*math.cos(-math.pi/2+i*math.pi/16),z+r*math.sin(-math.pi/2+i*math.pi/16)) for i in range(17)]
        profile += [(xmount,z+r)]
        prism_y(name+' ear',profile,yy,.019,actuator_mat,.002)
    cyl(name+' pivot pin',(xpin,-.063,z),(xpin,.063,z),.014,bolt_mat,48)
    for yy in (-.066,.066):
        cyl(name+' retaining cap',(xpin,yy-.004,z),(xpin,yy+.004,z),.022,black_mat,48)

rear_mount = REACTION_FACE_X+REACTION_FACE_THICKNESS/2+.008
box('Rear clevis mounting plate',(rear_mount,0,axis_z),(.020,.145,.175),black_mat,.002)
for yy in (-.052,.052):
    for zz in (axis_z-.065,axis_z+.065):
        small_bolt_x('Rear mounting bolt',rear_mount+.011,yy,zz,.0055)
clevis('Rear clevis',rear_mount+.012,-.474+ASSEMBLY_SHIFT_X,axis_z)
xcyl('Rear actuator eye stem',-.474+ASSEMBLY_SHIFT_X,-.385+ASSEMBLY_SHIFT_X,0,axis_z,.026,actuator_mat)
a,b = ACTUATOR_BODY_X_RANGE
xcyl('Actuator main cylinder',a,b,0,axis_z,ACTUATOR_BODY_RADIUS,actuator_mat,96)
for xx in (a+.018,b-.020):
    box('Cylinder end cap',(xx,0,axis_z),(.035,.145,.145),actuator_mat,.004)
for yy in (-ACTUATOR_TIE_ROD_OFFSET,ACTUATOR_TIE_ROD_OFFSET):
    for dz in (-ACTUATOR_TIE_ROD_OFFSET,ACTUATOR_TIE_ROD_OFFSET):
        xcyl('Cylinder longitudinal tie rod',a-.011,b+.025,yy,axis_z+dz,ACTUATOR_TIE_ROD_RADIUS,black_mat,32)
        small_bolt_x('Tie rod retaining nut',b+.025,yy,axis_z+dz,.006)
# Large square rod-end manifold and its stepped gland.
box('Actuator front manifold',(b-.007,0,axis_z),ACTUATOR_HEAD_SIZE,actuator_mat,.003)
xcyl('Rod gland collar',b+.045,b+.071,0,axis_z,.046,black_mat)
xcyl('Chrome piston rod',b+.058,LOAD_CELL_CENTER_X-LOAD_CELL_LENGTH/2,0,axis_z,ACTUATOR_ROD_RADIUS,chrome_mat,96)
# Load cell bolted disc stack, not an oversized hydraulic cylinder.
lc0 = LOAD_CELL_CENTER_X-LOAD_CELL_LENGTH/2
lc1 = LOAD_CELL_CENTER_X+LOAD_CELL_LENGTH/2
xcyl('Load cell core',lc0,lc1,0,axis_z,LOAD_CELL_RADIUS*.89,black_mat,96)
for xx in (lc0+.006,lc1-.006):
    xcyl('Load cell flange',xx-.007,xx+.007,0,axis_z,LOAD_CELL_RADIUS,actuator_mat,96)
for i in range(8):
    t = math.tau*i/8
    yy,zz = .050*math.cos(t),axis_z+.050*math.sin(t)
    small_bolt_x('Load cell flange screw',lc1+.001,yy,zz,.0034)
xcyl('Load cell output adaptor',lc1,lc1+.047,0,axis_z,.025,chrome_mat)
xcyl('Specimen eye coupling',lc1+.038,.467+ASSEMBLY_SHIFT_X,0,axis_z,.030,actuator_mat)
front_face = COLUMN_X-COLUMN_DEPTH/2
box('Specimen clevis attachment plate',(front_face-.010,0,axis_z),(.020,.145,.175),black_mat,.002)
clevis('Specimen clevis',front_face-.020,.469+ASSEMBLY_SHIFT_X,axis_z)
# Four real through-bolts fixing the actuator bracket to the specimen flange.
for yy in (-.055,.055):
    for zz in (axis_z-.063,axis_z+.063):
        xcyl('Specimen attachment through bolt',front_face-.030,front_face+.037,yy,zz,.005,bolt_mat,32)
        small_bolt_x('Specimen attachment nut',front_face+.037,yy,zz,.006)

# Compact electro-hydraulic servo manifold on top of the cylinder head.
valve_base_z = axis_z+ACTUATOR_HEAD_SIZE[2]/2
box('Servo manifold top block',(-.005+ASSEMBLY_SHIFT_X,0,valve_base_z+.020),(.228,.154,.040),actuator_mat,.002)
for xx in (-.067+ASSEMBLY_SHIFT_X,.047+ASSEMBLY_SHIFT_X):
    box('Servo valve aluminium base',(xx,0,valve_base_z+.047),(.079,.098,.014),valve_mat,.001)
    box('Servo valve body',(xx,0,valve_base_z+.066),(.052,.065,.030),valve_mat,.003)
    box('Servo valve pilot stage',(xx,0,valve_base_z+.088),(.031,.044,.014),valve_mat,.002)
    for yy in (-.037,.037):
        for dx in (-.027,.027):
            zcyl('Servo valve screw',xx+dx,yy,valve_base_z+.057,.003,.007,black_mat,6)
    cyl('Valve electrical connector',(xx,.031,valve_base_z+.069),(xx,.053,valve_base_z+.069),.010,black_mat,32)
# Two plugged hydraulic elbow fittings on the near side, as shown in clean CAD.
for xx in (-.067+ASSEMBLY_SHIFT_X,.047+ASSEMBLY_SHIFT_X):
    cyl('Manifold port',(xx,-.070,valve_base_z+.010),(xx,-.103,valve_base_z+.010),.015,valve_mat,6)
    cyl('Hydraulic elbow neck',(xx,-.103,valve_base_z+.010),(xx,-.103,valve_base_z+.031),.011,valve_mat,32)
    zcyl('Hydraulic fitting cap',xx,-.103,valve_base_z+.032,.015,.014,valve_mat,6)
# Tiny load-cell cable socket, without adding cable clutter or new equipment.
cyl('Load cell connector',(LOAD_CELL_CENTER_X,-.049,axis_z-.024),(LOAD_CELL_CENTER_X,-.075,axis_z-.024),.008,black_mat,32)

# -------------------------- studio, orthographic camera --------------------------
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = TEST_SAMPLES if args.quality == 'test' else FINAL_SAMPLES
scene.cycles.use_adaptive_sampling = True
scene.cycles.adaptive_threshold = .04 if args.quality == 'test' else FINAL_NOISE_THRESHOLD
scene.cycles.use_denoising = True
scene.cycles.denoiser = 'OPENIMAGEDENOISE'
scene.cycles.denoising_use_gpu = False
scene.cycles.seed = RENDER_SEED
scene.cycles.max_bounces = 8
scene.cycles.diffuse_bounces = 4
scene.cycles.glossy_bounces = 4
scene.cycles.transparent_max_bounces = 4
scene.cycles.use_auto_tile = True
scene.cycles.tile_size = 512
scene.render.threads_mode = 'AUTO'
# Use the available NVIDIA GPU, with CPU fallback for another machine.
device_names=[]
prefs = bpy.context.preferences.addons['cycles'].preferences
for backend in ('OPTIX','CUDA'):
    try:
        prefs.compute_device_type = backend
        prefs.get_devices()
        available=[d for d in prefs.devices if d.type == backend]
        if available:
            for d in prefs.devices:
                d.use = d.type == backend
            device_names=[d.name for d in available]
            scene.cycles.device='GPU'
            break
    except Exception:
        continue
if not device_names:
    scene.cycles.device='CPU'
    device_names=['CPU']
scene.world.use_nodes=True
scene.world.node_tree.nodes['Background'].inputs['Color'].default_value=(.80,.84,.90,1)
scene.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.40

def area(name,loc,power,size,target):
    bpy.ops.object.light_add(type='AREA',location=loc)
    obj=bpy.context.object
    obj.name=name
    obj.data.energy=power
    obj.data.shape='DISK'
    obj.data.size=size
    obj.rotation_euler=(Vector(target)-obj.location).to_track_quat('-Z','Y').to_euler()
area('Large neutral key',(-1.2,-3.5,5.0),460,3.3,(0,0,.7))
area('Soft front fill',(3.3,-1.0,3.0),230,3.2,(0,0,.7))
area('Broad rear separation',(-.3,3.0,4.0),450,3.0,(-.2,0,.7))

bpy.ops.object.camera_add()
cam=bpy.context.object
cam.name='Actuator-side orthographic camera'
cam.data.type='ORTHO'
cam.data.lens=50
scene.camera=cam
rot=Vector(CAMERA_DIRECTION).to_track_quat('Z','Y')
cam.rotation_mode='QUATERNION'
cam.rotation_quaternion=rot
# Fit the complete finite slab and equipment tightly to the 3:2 frame.
bpy.context.view_layer.update()
points=[]
for obj in scene.objects:
    if obj.type in {'MESH','CURVE'}:
        points.extend([obj.matrix_world @ Vector(c) for c in obj.bound_box])
inv=rot.inverted()
local=[inv @ p for p in points]
lo=[min(p[i] for p in local) for i in range(3)]
hi=[max(p[i] for p in local) for i in range(3)]
center=rot @ Vector([(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,(lo[2]+hi[2])/2])
cam.location=center+Vector(CAMERA_DIRECTION).normalized()*8
aspect=FINAL_RESOLUTION[0]/FINAL_RESOLUTION[1]
# Orthographic scale is horizontal width in landscape output.
cam.data.ortho_scale=max(hi[0]-lo[0],(hi[1]-lo[1])*aspect)*CAMERA_MARGIN
cam.data.clip_end=100
scene.render.resolution_x,scene.render.resolution_y = TEST_RESOLUTION if args.quality=='test' else FINAL_RESOLUTION
scene.render.resolution_percentage=100
if args.quality == 'detail':
    # Native final pixel density, cropped to concrete and base anchorage for QA.
    scene.render.use_border = scene.render.use_crop_to_border = True
    scene.render.border_min_x, scene.render.border_max_x = .26, .80
    scene.render.border_min_y, scene.render.border_max_y = .20, .58
scene.render.film_transparent=True
scene.render.image_settings.file_format='PNG'
scene.render.image_settings.color_mode='RGBA'
scene.render.image_settings.color_depth='8'
scene.render.image_settings.compression=25
scene.view_settings.view_transform='AgX'
scene.view_settings.look='AgX - Medium High Contrast'
scene.view_settings.exposure=0
scene.view_settings.gamma=1
scene.render.use_file_extension=True
# White copies are alpha-composited in display sRGB, giving exact paper white.
# Pillow is provided by the system Python (Blender's own Python need not have it).
def paper_copy(path):
    code = """from PIL import Image
from pathlib import Path
import sys
p=Path(sys.argv[1])
im=Image.open(p).convert('RGBA')
white=Image.new('RGBA',im.size,(255,255,255,255))
white.alpha_composite(im)
white.convert('RGB').save(str(p).replace('_transparent.png','_white.png'),dpi=(600,600))
white.thumbnail((1500,1000))
white.convert('RGB').save(str(p).replace('_transparent.png','_preview.jpg'),quality=94)
"""
    subprocess.run(['python','-c',code,str(path)],check=True)

bpy.context.preferences.filepaths.save_version=0
variants=['blue']
records=[]
for variant in variants:
    h = COLUMN_BLUE_HEX
    column_mat.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=linear_hex(h)
    column_mat.diffuse_color=linear_hex(h)
    prefix=(args.quality+'_' if args.quality!='final' else '')+'setup_'+variant
    path=OUT/(prefix+'_transparent.png')
    scene.render.filepath=str(path)
    t=time.perf_counter()
    if args.quality == 'final':
        bpy.ops.wm.save_as_mainfile(filepath=str(OUT/('setup_'+variant+'.blend')),compress=True)
    bpy.ops.render.render(write_still=True)
    elapsed=time.perf_counter()-t
    paper_copy(path)
    records.append({'variant':variant,'material_srgb_hex':'#'+h,'transparent':str(path),'white':str(path).replace('_transparent.png','_white.png'),'render_seconds':round(elapsed,2)})
    print('RENDER_COMPLETE',variant,round(elapsed,2),flush=True)
report={
    'blender_version':bpy.app.version_string,
    'engine':'Cycles','devices':device_names,'resolution':[scene.render.resolution_x,scene.render.resolution_y],
    'samples_max':scene.cycles.samples,'adaptive_threshold':scene.cycles.adaptive_threshold,
    'denoiser':'OpenImageDenoise CPU','tile_size':scene.cycles.tile_size,
    'camera':'orthographic actuator-side','ortho_scale_m':cam.data.ortho_scale,
    'view_transform':'AgX / Medium High Contrast','film_transparent':True,'seed':RENDER_SEED,
    'quality':args.quality,'cropped_to_border':scene.render.use_crop_to_border,
    'column_center_x_m':COLUMN_X,'specimen_block_center_x_m':SPECIMEN_BLOCK_CENTER_X,
    'reaction_and_actuator_shift_x_m':ASSEMBLY_SHIFT_X,
    'records':records,'total_seconds':round(time.perf_counter()-start_time,2),
    'estimated_geometry':[
        'Column I-section dimensions and flange/web thickness, nominal 1.000 m clear height.',
        'Concrete block dimensions, stepped specimen toe and spacing between blocks.',
        'Reaction plate thickness, slot extent, four stiffener positions and fixture anchorage.',
        'Actuator envelope, piston extension, clevis dimensions, load-cell disc and servo-valve details.',
        'Hold-down channel sections, threaded rod sizes, anchor spacing and small floor sockets.'
    ],
    'reference_scope':'Clean CAD assembly governs included equipment. Photo-only surrounding frames, hoses, labels and adjacent tests are omitted.'
}
(OUT/('render_settings_'+args.quality+'.json')).write_text(json.dumps(report,indent=2),encoding='utf-8')
print('ALL_COMPLETE',json.dumps(report),flush=True)
