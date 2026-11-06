function tests = tao_tests
%TAO_TESTS Regression cases for the TAO script. Run: runtests('tao_tests')
tests = functiontests(localfunctions);
end

function test_script_default(tc)
% Pressing Run prints only COMPLETED, the NCF table and the J table.
output = evalc('simulate_tao');
close(findobj(groot, 'Type', 'figure', 'Tag', 'tao'));
r = result;
verifyEqual(tc, r.status, 'COMPLETED');
verifyEqual(tc, strtrim(output), strtrim(evalc('disp(r.status); disp(r.ncf); disp(r.J)')));
verifyEqual(tc, r.ncf.NCF_margin, [0.411321; 0.462714], 'AbsTol', 1e-5);
verifyEqual(tc, r.J.Value, [40; 21.98; 35.58; 9.75; 10; 10.23; 2.47]);
end

function test_stiff_specimen(tc)
% Doubled specimen stiffness still completes, with lower numerical margin.
r = tao_model(2, 1);
verifyEqual(tc, r.status, 'COMPLETED');
verifyEqual(tc, r.ncf.NCF_margin, [0.217635; 0.635621], 'AbsTol', 1e-5);
verifyEqual(tc, r.J.Value, [43.5; 25.41; 36.57; 15.81; 16.03; 16.38; 9.49]);
end

function test_soft_specimen_unstable(tc)
% Halved specimen stiffness destabilizes the outer loop; no simulation is run.
r = tao_model(0.5, 1);
verifyEqual(tc, r.status, 'UNSTABLE');
verifyGreaterThan(tc, r.max_pole(1), 1);
verifyFalse(tc, isfield(r, 'J'));
end
