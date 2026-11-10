function r = p3_hybrid(nm, Td, Gd, k_mm, ag, dt, simulate)
%P3_HYBRID Closed hybrid loop: dd = N(fm, ag), ddl = G dd, dm = T ddl, fm = k dm.
% Returns coupled-loop max |z pole| and, if stable and simulate, J1-J3 of
% raw dm against d_n (= dd, before G). Divergent runs return no metrics. Units: dd/dm [mm], k_mm [N/mm], J1 [ms], J2/J3 [%].
N = ss(nm.A, [nm.B_fm nm.B_ag], nm.C, [nm.D_fm nm.D_ag], dt, ...
    'InputName', {'fm', 'ag'}, 'OutputName', 'dd');
G = ss(Gd); G.InputName = 'dd'; G.OutputName = 'ddl';
T = ss(Td); T.InputName = 'ddl'; T.OutputName = 'dm';
K = ss([], [], [], k_mm, dt, 'InputName', 'dm', 'OutputName', 'fm');
cl = connect(N, G, T, K, 'ag', {'dd', 'dm'});
r.max_pole = max(abs(eig(cl.A)));
r.stable = r.max_pole < 1;
[r.J1, r.J2, r.J3, r.dd, r.dm] = deal(NaN, NaN, NaN, [], []);
if nargin < 7, simulate = true; end
force = strcmp(simulate, 'force');          % 'force': simulate even if unstable (no metrics)
if ~force && (~r.stable || ~simulate), return, end
y = lsim(cl, ag, (0:numel(ag)-1)'*dt);
dd = y(:, 1); dm = y(:, 2); r.dd = dd; r.dm = dm;
if ~r.stable, return, end
r.J1 = 1000*finddelay(dd, dm)*dt;                  % Silva J1, delay in ms = 1000 k/fs
r.J2 = 100*rms(dm - dd)/rms(dd);                   % Silva J2
r.J3 = 100*max(abs(dm - dd))/max(abs(dd));         % Silva J3
end
