%% Rebuild and export the direct-from-Simulink Bouc-Wen cases
repo_root=fileparts(fileparts(mfilename('fullpath')));
cd(repo_root);

try
    tune_script=fullfile(repo_root,'bouc-wen','tune_bouc_wen_closed_loop.m');
    open(tune_script); drawnow;
    run(tune_script);

    repo_root=fileparts(fileparts(mfilename('fullpath')));
    cd(repo_root);
    export_script=fullfile(repo_root,'bouc-wen','export_retuned_case_ii_trace.m');
    open(export_script); drawnow;
    run(export_script);

    repo_root=fileparts(fileparts(mfilename('fullpath')));
    cd(fullfile(repo_root,'bouc-wen'));
    direct_calibration_script=fullfile(repo_root,'bouc-wen','calibrate_bouc_wen_aisc_direct.m');
    open(direct_calibration_script); drawnow;
    run(direct_calibration_script);

    output_dir=fullfile(repo_root,'bouc-wen','output');
    copyfile(fullfile(output_dir,'bouc_wen_closed_loop_retuned.mat'), ...
        fullfile(output_dir,'bouc_wen_closed_loop_lse_0p2.mat'));
    copyfile(fullfile(output_dir,'controller_a_bouc_wen_case_ii_retuned.mat'), ...
        fullfile(output_dir,'controller_a_bouc_wen_case_ii_lse_0p2.mat'));

    repo_root=fileparts(fileparts(mfilename('fullpath')));
    archive_script=fullfile(repo_root,'bouc-wen','export_archived_simulink_signals.m');
    open(archive_script); drawnow;
    run(archive_script);

    repo_root=fileparts(fileparts(mfilename('fullpath')));
    report_dir=fullfile(repo_root,'bouc-wen','technical-report');
    report_builders={fullfile(report_dir,'build_static_plots.py'), ...
        fullfile(report_dir,'build_bouc_wen_comparison.py'), ...
        fullfile(report_dir,'build_cyclic_protocol.py')};
    for builder_index=1:numel(report_builders)
        [builder_status,builder_output]=system(sprintf('python "%s"',report_builders{builder_index}));
        fprintf('%s',builder_output);
        if builder_status~=0, error('Report builder failed: %s',report_builders{builder_index}); end
    end

    status_file=fullfile(repo_root,'bouc-wen','output','direct_pipeline_status.txt');
    fid=fopen(status_file,'w');
    fprintf(fid,'PASS\n%s\n',char(datetime('now','Format','yyyyMMdd''T''HHmmss')));
    fclose(fid);
catch pipeline_error
    repo_root=fileparts(fileparts(mfilename('fullpath')));
    status_file=fullfile(repo_root,'bouc-wen','output','direct_pipeline_status.txt');
    fid=fopen(status_file,'w');
    fprintf(fid,'FAIL\n%s\n',pipeline_error.getReport('extended','hyperlinks','off'));
    fclose(fid);
    rethrow(pipeline_error);
end
