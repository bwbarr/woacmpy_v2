import woacmpy_v2.woacmpy_classes as wc
import woacmpy_v2.woacmpy_observations as wo
import woacmpy_v2.woacmpy_global as wg
import woacmpy_v2.woacmpy_track as wt


# ====================== File paths and definitions for accessing model data for WOACMPY ===========


def use_run(name,startTime,endTime,timedel):

    if name[:6] == 'Harvey':
        if name == 'Harvey_230116_full_nospray':
            run_path = '/home/orca3/bwbarr/runs/harvey/run_230116_full_nospray' 
            w2c_path = '/home/orca3/bwbarr/runs/harvey/run_230116_full_nospray/w2c' 
            w2c_filename = 'harvey_1.log.csv'
            hasObs = True 
            run = wc.Run(run_path,w2c_path=w2c_path,w2c_filename=w2c_filename,hasObs=hasObs)
        elif name == 'Harvey_230116_full_wispray':
            run_path = '/home/orca3/bwbarr/runs/harvey/run_230116_full_wispray' 
            w2c_path = '/home/orca3/bwbarr/runs/harvey/run_230116_full_wispray/w2c' 
            w2c_filename = 'harvey_1.log.csv' 
            hasObs = True 
            run = wc.Run(run_path,w2c_path=w2c_path,w2c_filename=w2c_filename,hasObs=hasObs)
        run.strmname = 'Harvey'
        run.strmtag = 'har'

    elif name[:7] == 'Michael':
        if name == 'Michael_230116_full_nospray_CTL':
            run_path = '/home/orca3/bwbarr/runs/michael/run_230116_full_nospray_CTL' 
            w2c_path = '/home/orca3/bwbarr/runs/michael/run_230116_full_nospray_CTL/w2c'
            w2c_filename = 'michael_1.log.csv' 
            hasObs = True 
            run = wc.Run(run_path,w2c_path=w2c_path,w2c_filename=w2c_filename,hasObs=hasObs)
        elif name == 'Michael_230116_full_wispray_CTL':
            run_path = '/home/orca3/bwbarr/runs/michael/run_230116_full_wispray_CTL' 
            w2c_path = '/home/orca3/bwbarr/runs/michael/run_230116_full_wispray_CTL/w2c'
            w2c_filename = 'michael_1.log.csv' 
            hasObs = True 
            run = wc.Run(run_path,w2c_path=w2c_path,w2c_filename=w2c_filename,hasObs=hasObs)
        run.strmname = 'Michael'
        run.strmtag = 'mic'

    elif name[:8] == 'Florence':
        if name == 'Florence_230116_full_nospray':
            run_path = '/home/orca3/bwbarr/runs/florence/run_230116_full_nospray'
            w2c_path = '/home/orca3/bwbarr/runs/florence/run_230116_full_nospray/w2c'
            w2c_filename = 'florence_1.log.csv'
            hasObs = True 
            run = wc.Run(run_path,w2c_path=w2c_path,w2c_filename=w2c_filename,hasObs=hasObs)
        elif name == 'Florence_230116_full_wispray':
            run_path = '/home/orca3/bwbarr/runs/florence/run_230116_full_wispray'
            w2c_path = '/home/orca3/bwbarr/runs/florence/run_230116_full_wispray/w2c'
            w2c_filename = 'florence_1.log.csv'
            hasObs = True 
            run = wc.Run(run_path,w2c_path=w2c_path,w2c_filename=w2c_filename,hasObs=hasObs)
        run.strmname = 'Florence'
        run.strmtag = 'flo'

    elif name[:6] == 'Dorian':
        if name == 'Dorian_230116_WRFreinit19083012_full_nospray':
            run_path = '/home/orca3/bwbarr/runs/dorian/run_230116_WRFreinit19083012_full_nospray'
            w2c_path = '/home/orca3/bwbarr/runs/dorian/run_230116_WRFreinit19083012_full_nospray/w2c'
            w2c_filename = 'dorian_1.log.csv'
            hasObs = True 
            run = wc.Run(run_path,w2c_path=w2c_path,w2c_filename=w2c_filename,hasObs=hasObs)
        elif name == 'Dorian_230116_WRFreinit19083012_full_wispray':
            run_path = '/home/orca3/bwbarr/runs/dorian/run_230116_WRFreinit19083012_full_wispray'
            w2c_path = '/home/orca3/bwbarr/runs/dorian/run_230116_WRFreinit19083012_full_wispray/w2c'
            w2c_filename = 'dorian_1.log.csv'
            hasObs = True 
            run = wc.Run(run_path,w2c_path=w2c_path,w2c_filename=w2c_filename,hasObs=hasObs)
        run.strmname = 'Dorian'
        run.strmtag = 'dor'

    elif name[:5] == 'Irene':
        if name == 'Irene_230415_copyDKS_full_nospray':
            run_path = '/home/orca3/bwbarr/runs/irene/run_230415_copyDKS_full_nospray'
            w2c_path = '/home/orca3/bwbarr/runs/irene/run_230415_copyDKS_full_nospray/w2c'
            w2c_filename = 'irene_1.log.csv'
            hasObs = True 
            run = wc.Run(run_path,w2c_path=w2c_path,w2c_filename=w2c_filename,hasObs=hasObs)
        elif name == 'Irene_230415_copyDKS_full_wispray':
            run_path = '/home/orca3/bwbarr/runs/irene/run_230415_copyDKS_full_wispray'
            w2c_path = '/home/orca3/bwbarr/runs/irene/run_230415_copyDKS_full_wispray/w2c'
            w2c_filename = 'irene_1.log.csv'
            hasObs = True 
            run = wc.Run(run_path,w2c_path=w2c_path,w2c_filename=w2c_filename,hasObs=hasObs)
        run.strmname = 'Irene'
        run.strmtag = 'ire'

    elif name[:7] == 'UMWMGLB':
        if name == 'UMWMGLB_210624_ccmp_global':
            run_path = '/home/orca3/bwbarr/runs/umwm3_solo/210624_ccmp_global'
            thermo_path = '/home/orca/bwbarr/analysis/210625_UMWM_global_spray/220803_process_ERA5/netCDFfiles'
            run = wc.Run(run_path,thermo_path=thermo_path)
        elif name == 'UMWMGLB_210624_ccmp_global_SSBased':
            run_path = '/home/orca3/bwbarr/runs/umwm3_solo/210624_ccmp_global'
            thermo_path = '/home/orca/bwbarr/analysis/210625_UMWM_global_spray/220803_process_ERA5/netCDFfiles'
            sprwrt_path = '/home/orca/bwbarr/analysis/uwincmpy_saved_ncdf/220909_globalsprayHFs/SSBased'
            run = wc.Run(run_path,thermo_path=thermo_path,sprwrt_path=sprwrt_path)
        elif name == 'UMWMGLB_210624_ccmp_global_WiBased':
            run_path = '/home/orca3/bwbarr/runs/umwm3_solo/210624_ccmp_global'
            thermo_path = '/home/orca/bwbarr/analysis/210625_UMWM_global_spray/220803_process_ERA5/netCDFfiles'
            sprwrt_path = '/home/orca/bwbarr/analysis/uwincmpy_saved_ncdf/220909_globalsprayHFs/WiBased'
            run = wc.Run(run_path,thermo_path=thermo_path,sprwrt_path=sprwrt_path)
        run.strmname = 'Global'
        run.strmtag = 'glb'

    elif name[:8] == 'Nor18Jan':
        if name == 'Nor18Jan_230824_KComl_noML':
            run_path = '/srv/seolab/bbarr/runs/wrf/run_230824_KComl_noML'
            run = wc.Run(run_path)
        elif name == 'Nor18Jan_230824_KComl_KC':
            run_path = '/srv/seolab/bbarr/runs/wrf/run_230824_KComl_KC'
            run = wc.Run(run_path)
        elif name == 'Nor18Jan_231010_KComl_KC':
            run_path = '/srv/seolab/bbarr/runs/wrf/run_231010_KComl_KC'
            run = wc.Run(run_path)
        run.strmname = 'Nor18Jan'
        run.strmtag = 'n18jan'

    elif name[:5] == 'Henri':
        if name == 'Henri_251027_isftcflx50000':
            run_path = '/srv/data2/bwbarr/runs_Discover/henri/run_251027_isftcflx50000'
            run = wc.Run(run_path)
        elif name == 'Henri_251027_isftcflx50001':
            run_path = '/srv/data2/bwbarr/runs_Discover/henri/run_251027_isftcflx50001'
            run = wc.Run(run_path)
        run.strmname = 'Henri'
        run.strmtag = 'hen'

    elif name[:9] == 'MOM6Intro':
        if name == 'MOM6Intro_zstar':
            casename = 'g.e3_b03_tx1_12.GJRAv4.TL319_t1_12_zstar_N75.tx1_12.2025.002'
            run_path = '/glade/derecho/scratch/gmarques/archive/'+casename+'/ocn/hist'
            run = wc.Run(run_path,casename=casename)
        elif name == 'MOM6Intro_hybrid':
            casename = 'g.e3_b03_tx1_12.GJRAv4.TL319_t1_12_hycom1_N75.tx1_12.2025.003'
            run_path = '/glade/derecho/scratch/gmarques/archive/'+casename+'/ocn/hist'
            run = wc.Run(run_path,casename=casename)
        run.strmname = 'MOM6Intro'
        run.strmtag = 'm6i'

    # Define time-stepping information and track
    run.startTime = startTime
    run.endTime = endTime
    run.timedel = timedel
    if timedel[0] == 'hours':
        run.n_timesteps = int((endTime - startTime).total_seconds()/3600/timedel[1] + 1)
    elif timedel[0] == 'minutes':
        run.n_timesteps = int((endTime - startTime).total_seconds()/60/timedel[1] + 1)
    elif timedel[0] == 'days':
        run.n_timesteps = int((endTime - startTime).total_seconds()/3600/24/timedel[1] + 1)
    elif timedel[0] == 'months':
        run.n_timesteps = int(((endTime.year - startTime.year)*12 + (endTime.month - startTime.month))/timedel[1] + 1)
    run.steplist = range(run.n_timesteps)
    if wg.useSRinfo:    # Import model storm track if selected
        run.track = wt.atcf_csv(run.w2c_path+'/w2c/'+run.w2c_filename)

    # Load observations
    if run.hasObs:
        if run.strmname not in wo.StormObs.StormNamesUsed: 
            # Obs object has start and end times of first instance of run.strmname that occurs
            newobs = wo.StormObs(run.strmname,run.startTime,run.endTime)
        run.myobs = wo.StormObs.ObsObjectsUsed[wo.StormObs.StormNamesUsed.index(run.strmname)]

    return run


