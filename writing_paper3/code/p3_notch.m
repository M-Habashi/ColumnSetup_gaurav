function notch = p3_notch(f_n, A_c, tau_b, dt)
%P3_NOTCH Notch N(s) = (s^2+2zz wn s+wn^2)/(s^2+2zp wn s+wn^2) per delay budget.
% Depth zz/zp = 1/A_c, zp = tau_b*wn/(2(1-1/A_c)) so that tau = 2(zp-zz)/wn.
% Inputs f_n [Hz], tau_b [s] (vector); delays reported in [ms] from the tustin form.
wn = 2*pi*f_n; depth = 1/A_c;
notch = struct('tau_b_ms', num2cell(1000*tau_b));
for j = 1:numel(tau_b)
    zp = tau_b(j)*wn/(2*(1 - depth)); zz = depth*zp;
    N = tf([1 2*zz*wn wn^2], [1 2*zp*wn wn^2]); Nd = c2d(N, dt, 'tustin');
    phN = @(fh) -angle(squeeze(freqresp(Nd, 2*pi*fh(:))))./(2*pi*fh(:))*1000;
    notch(j).f_n_hz = f_n; notch(j).zeta_z = zz; notch(j).zeta_p = zp; notch(j).N = N;
    notch(j).tau_formula_ms = 1000*2*(zp - zz)/wn;
    notch(j).tau_meas_1Hz_ms = phN(1);
    notch(j).tau_meas_2_10Hz_ms = mean(phN(linspace(2, 10, 50)));
end
end
