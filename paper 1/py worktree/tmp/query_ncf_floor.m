clearvars;
repo_root = fileparts(fileparts(mfilename('fullpath')));
cd(repo_root);
Building_c=1; plot_on='n'; modified=1; consider_damage=0; b_th=.13;
num_add=0; enable_indicator_plot=0; test_name='query'; real_time='n';
fs=4096; dt_rths=1/fs; ii=1;
F1_input_file; F1_Modifications; F2_controller;
k_values=(0.45:0.025:0.80)';
ncf_a=zeros(size(k_values)); ncf_b=zeros(size(k_values));
for i=1:numel(k_values)
    ncf_a(i)=sim_helper(k_values(i),1.0);
    ncf_b(i)=sim_helper(k_values(i),0.0);
end
disp(table(k_values,ncf_a,ncf_b));
save(fullfile(repo_root,'tmp','query_ncf_floor.mat'),'k_values','ncf_a','ncf_b');
