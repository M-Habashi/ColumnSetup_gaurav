function model = p3_num_model(hs, dt)
%P3_NUM_MODEL Discrete numerical substructure (copy of vHS numericalSubstructureDiscrete).
% Newmark average acceleration. Inputs fm [N], ag [m/s^2]; output dd [mm].
n = hs.n_floor; h = dt; beta = 1/4; gamma = 1/2;
a0 = 1/(beta*h^2); a1 = gamma/(beta*h); a2 = 1/(beta*h);
a3 = 1/(2*beta)-1; a4 = gamma/beta-1; a5 = h*(gamma/(2*beta)-1);
solver = (hs.K + a0*hs.M + a1*hs.C)\eye(n);
state_to_disp = solver*[a0*hs.M + a1*hs.C, a2*hs.M + a4*hs.C, a3*hs.M + a5*hs.C];
force_to_disp = solver*(hs.force_to_floor*hs.force_sign);
ag_to_disp = solver*hs.ground_force_gain;
I = eye(n); O = zeros(n);
model.A = zeros(3*n); model.B_fm = zeros(3*n, 1); model.B_ag = zeros(3*n, 1);
model.A(1:n, :) = state_to_disp;
model.B_fm(1:n) = force_to_disp;
model.B_ag(1:n) = ag_to_disp;
model.A(2*n+1:3*n, :) = a0*(state_to_disp - [I, O, O]) - a2*[O, I, O] - a3*[O, O, I];
model.B_fm(2*n+1:3*n) = a0*force_to_disp;
model.B_ag(2*n+1:3*n) = a0*ag_to_disp;
model.A(n+1:2*n, :) = [O, I, O] + h*((1-gamma)*[O, O, I] + gamma*model.A(2*n+1:3*n, :));
model.B_fm(n+1:2*n) = h*gamma*model.B_fm(2*n+1:3*n);
model.B_ag(n+1:2*n) = h*gamma*model.B_ag(2*n+1:3*n);
model.C = 1000*(hs.interface_from_floor*state_to_disp);
model.D_fm = 1000*(hs.interface_from_floor*force_to_disp + hs.interface_from_force*hs.force_sign);
model.D_ag = 1000*(hs.interface_from_floor*ag_to_disp);
end
