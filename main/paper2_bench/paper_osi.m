function [b, st] = paper_osi(u, y, st)
%PAPER_OSI NCF OSI and adaptive factor exactly as written in Paper 2 Section 3.1.
%   st = paper_osi('init', L0fun, prm)   L0fun(f_hz) returns the initial loop C*H0
%   [b, st] = paper_osi(u_blk, y_blk, st) consumes one update block (Delta t)
%   and returns b_OSI; st.lambda holds lambda_{n+1}.
% Only deviation from the text: the second-smallest bin of beta is reported.

if ischar(u)
    p = st;                                    % parameters (Table 2)
    N = p.Tw*p.fs;
    f = (0:N/2)'*p.fs/N;
    k = f >= p.band(1) & f <= p.band(2) & ~(f >= 58 & f <= 62);
    st = p;
    st.N = N; st.nb = p.dt*p.fs; st.bins = find(k); st.f = f(k);
    st.w = 0.5*(1 - cos(2*pi*(0:N-1)'/(N - 1)));                    % Hann
    st.L0 = y(st.f);
    st.G = logspace(log10(0.5), log10(6), 25);
    st.ub = zeros(N, 1); st.yb = zeros(N, 1); st.filled = 0; st.n = 0;
    st.puu = []; st.pyy = []; st.pyu = [];
    st.pyy0 = 0; st.nref = 0; st.lgs = zeros(size(st.f));
    st.lambda = 1;
    if ~isfield(st, 'recovery'), st.recovery = 'median'; end   % diagnosis switches
    if ~isfield(st, 'eta_q'), st.eta_q = st.eta_s; end
    if ~isfield(st, 'gfit'), st.gfit = 'bin'; end
    st.pyyq = [];
    b = st;
    return
end

nb = numel(u);
st.ub = [st.ub(nb+1:end); u(:)];
st.yb = [st.yb(nb+1:end); y(:)];
st.filled = min(st.filled + nb, st.N);
b = NaN;
if st.filled < st.N, return, end
st.n = st.n + 1;

U = fft(st.w.*st.ub); U = U(st.bins);
Y = fft(st.w.*st.yb); Y = Y(st.bins);
puu = abs(U).^2; pyy = abs(Y).^2; pyu = Y.*conj(U);
if isempty(st.puu)
    st.puu = puu; st.pyy = pyy; st.pyu = pyu;
else
    e = st.eta_s;
    st.puu = (1 - e)*st.puu + e*puu;
    st.pyy = (1 - e)*st.pyy + e*pyy;
    st.pyu = (1 - e)*st.pyu + e*pyu;
end

% direct identification
T = st.pyu./st.puu;
g2 = abs(st.pyu).^2./(st.puu.*st.pyy);
L = T./(1 - T);
Ls = complex(movmedian(real(L), 3), movmedian(imag(L), 3));
bid = chordal(Ls);
A = rms(st.ub) > st.eta_A*st.sigma_u;
lraw = st.puu/max(st.puu);
wid = A*g2.*lraw./(lraw + st.l_floor);

% output-power inference (reference: first t_ref seconds at lambda = 1)
if isempty(st.pyyq), st.pyyq = pyy; else, st.pyyq = (1 - st.eta_q)*st.pyyq + st.eta_q*pyy; end
if st.n*st.dt <= st.t_ref
    st.nref = st.nref + 1;
    st.pyy0 = st.pyy0 + (st.pyyq - st.pyy0)/st.nref;
else
    qobs = st.pyyq./st.pyy0;
    switch st.recovery
        case 'median', rec = median(qobs) < 1;
        case 'none', rec = false;
    end
    if rec
        st.lgs = st.r_g*st.lgs;                                     % recovery
    else
        qmod = abs((1 + st.L0)./(1 + st.lambda*st.L0.*st.G)).^2;
        if strcmp(st.gfit, 'joint')                                  % one g for all bins
            [~, i] = min(sum(abs(log(qobs) - log(qmod)), 1));
            i = repmat(i, size(qobs));
        else
            [~, i] = min(abs(log(qobs) - log(qmod)), [], 2);
        end
        st.lgs = (1 - st.eta_g)*st.lgs + st.eta_g*log(st.G(i)');
    end
end
gs = exp(st.lgs);
bpow = chordal(st.lambda*gs.*st.L0);
d = min(max((gs - 1)/(st.g_th - 1), 0), 1);
wpow = (1 - wid).*d;

% prior and per-frequency fusion
b0 = chordal(st.lambda*st.L0);
w0 = (1 - wid).*(1 - d);
beta = wid.*bid + wpow.*bpow + w0.*b0;
bs = sort(beta);
b = bs(2);

% adaptive factor
st.lambda = min(max(st.lambda*exp(st.kappa*(b - st.b_tar)), st.lambda_min), 1);
end

function c = chordal(L)
c = abs(1 + L)./sqrt(2*(1 + abs(L).^2));
end
