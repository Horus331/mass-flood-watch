# Turing diagnostics: diag_open2_feb24

2026-12-18T19:54:34Z on compute-2-08.int.turing.wpi.edu, job 2799389, repo b5b72f0bbf

## disk and quota

```
$ df -h /home/mgeldokla /home/mgeldokla/scratch /home/mgeldokla/scratch/lisflood
Filesystem                                                                                                                                                        Size  Used Avail Use% Mounted on
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/home/1c0b431a-0173-438f-85b5-1dfe3ac805cc     1.8P  1.2P  586T  68% /home
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  586T  68% /scratch
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  586T  68% /scratch
$ readlink -f /home/mgeldokla/scratch
/scratch/mgeldokla
$ quota -s
timeout: failed to run command ‘quota’: Permission denied
$ bash -c du -sh /home/mgeldokla/scratch/lisflood/* 2>/dev/null | sort -h | tail -n 50
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn84_i38_n
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn88_i13_c
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn88_i13_n
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn88_i20_c
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn88_i20_n
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn88_i38_c
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn88_i38_n
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn92_i13_c
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn92_i13_n
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn92_i20_c
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn92_i20_n
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn92_i38_c
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn92_i38_n
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn96_i13_c
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn96_i13_n
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn96_i20_c
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn96_i20_n
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn96_i38_c
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn96_i38_n
22G	/home/mgeldokla/scratch/lisflood/hwm2010_v1
22G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_a_m1114z
23G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_a_m1112z
26G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_a_m1106z
27G	/home/mgeldokla/scratch/lisflood/loso_v1
27G	/home/mgeldokla/scratch/lisflood/run_sep2021_proto_d3_sep2021_t2
27G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_d3_sep2023_20m
27G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_d3_sep2023_p
27G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_d3_sep2023_t2
28G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_fg_L1_0p5m
29G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_a_m1100z
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_18z_nb10p90
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_18z_nb20p75
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_18z_raw
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_sep2023_18z
34G	/home/mgeldokla/scratch/lisflood/amcnwm_v1
39G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_fg_L2_0p5m
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121012_m0
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121012_m1
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121012_m2
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121012_m3
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121012_m4
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121012_m5
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121012_m6
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121012_m7
41G	/home/mgeldokla/scratch/lisflood/inlets_v1
41G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120600_m0
57G	/home/mgeldokla/scratch/lisflood/statewide_v1
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_any
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_t2
195G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_probe_d3_10m_sep2023
$ du -sh /home/mgeldokla/scratch/lisflood
9.4T	/home/mgeldokla/scratch/lisflood
```

## Slurm limits (submit cap)

```
$ sacctmgr -n -P show assoc user=mgeldokla format=cluster,account,partition,qos,maxsubmit,maxjobs,grptres,maxwall
slurm|taomj||long,quick,short||||
$ sacctmgr -n -P show qos format=name,maxsubmitpu,maxjobspu,maxtrespu,maxwall,grpjobs,grpsubmit,flags
normal|||||||DenyOnLimit
short|100||cpu=1024,gres/gpu=12,mem=8T||||DenyOnLimit
long|100||cpu=256,gres/gpu=4,mem=3T||||DenyOnLimit
quick|20||cpu=64,gres/gpu=1,mem=256G||||DenyOnLimit
academic||24|cpu=64,gres/gpu=2,mem=250G||||DenyOnLimit
scavenger|||||||DenyOnLimit,NoReserve
service|||||||
$ sinfo -o %P %a %l %D %G %c %m
PARTITION AVAIL TIMELIMIT NODES GRES CPUS MEMORY
academic up 2-00:00:00 8 (null) 192 1536000
academic up 2-00:00:00 8 gpu:A30:4(S:0-1),gpumem:no_consume:24G 96 244140
short* up 1-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
short* up 1-00:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
short* up 1-00:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
short* up 1-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
short* up 1-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
short* up 1-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
short* up 1-00:00:00 30 (null) 64+ 512000+
short* up 1-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
long up 7-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
long up 7-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
long up 7-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
long up 7-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
long up 7-00:00:00 30 (null) 64+ 512000+
long up 7-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
quick up 12:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
quick up 12:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
quick up 12:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
quick up 12:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
quick up 12:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
quick up 12:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
quick up 12:00:00 30 (null) 64+ 512000+
quick up 12:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
research up infinite 24 (null) 64+ 512000+
research up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
research up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
research up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
research up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
research up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
scavenger up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
scavenger up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
scavenger up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
scavenger up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
scavenger up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
scavenger up infinite 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
scavenger up infinite 31 (null) 64+ 512000+
scavenger up infinite 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
scavenger up infinite 8 gpu:A30:4(S:0-1),gpumem:no_consume:24G 96 244140
$ scontrol show partition
PartitionName=academic
   AllowGroups=ALL AllowAccounts=courses,ch2650,che554,cs4341,cs525,cs539,cs541,cs595,ds504,rbe4744,rbe549,rbe595,cs545,ece545,cs3733,cs586,ph1110,ph1120,ph1140,cs534,cs534,cs568,cs568,cs568,rbe577,ds598,rbe577,cs553,cs553,ds501,ds553,ds551,cs551,cs547,ece33405,ece3405,rbe577,cs552,cs554,cs549,ece556,rbe594,rbe594,bcb699,cs542,cs3010,isp,ds5006,cs555,ds502,cs568,cs568,cs568,cs568,cs568,ece341,ece3
   AllocNodes=ALL Default=NO QoS=academic
   DefaultTime=12:00:00 DisableRootJobs=NO ExclusiveUser=NO ExclusiveTopo=NO GraceTime=0 Hidden=NO
   MaxNodes=4 MaxTime=2-00:00:00 MinNodes=1 LLN=NO MaxCPUsPerNode=UNLIMITED MaxCPUsPerSocket=UNLIMITED
   Nodes=compute-0-01,compute-3-[01-08],gpu-4-[21-29]
   PriorityJobFactor=1 PriorityTier=1 RootOnly=NO ReqResv=NO OverSubscribe=NO
   OverTimeLimit=NONE PreemptMode=REQUEUE
   State=UP TotalCPUs=2784 TotalNodes=18 SelectTypeParameters=NONE
   JobDefaults=DefCpuPerGPU=2
   DefMemPerCPU=2048 MaxMemPerNode=UNLIMITED
   TRES=cpu=2784,mem=26773260M,node=18,billing=2784,gres/gpu=36,gres/gpumem=231928233984
   ResumeTimeout=GLOBAL SuspendTimeout=GLOBAL SuspendTime=GLOBAL PowerDownOnIdle=NO

PartitionName=short
   AllowGroups=ALL DenyAccounts=courses,ch2650,che554,cs4341,cs525,cs539,cs541,cs595,ds504,rbe4744,rbe549,rbe595,cs545,ece545,ece545,cs3733,cs586,ph1110,ph1120,ph1140,cs534,cs534,cs568,cs568,cs568,rbe577,ds598,rbe577,cs553,cs553,ds501,ds553,ds551,cs551,cs547,ece33405,ece3405,rbe577,cs552,cs554,cs549,ece556,rbe594,rbe594,bcb699,cs542,cs3010,isp,ds5006,cs555,ds502,cs568,cs568,cs568,cs568,cs568,ece34
   AllocNodes=ALL Default=YES CpuBind=cores  QoS=short
   DefaultTime=1-00:00:00 DisableRootJobs=NO ExclusiveUser=NO ExclusiveTopo=NO GraceTime=0 Hidden=NO
   MaxNodes=UNLIMITED MaxTime=1-00:00:00 MinNodes=1 LLN=NO MaxCPUsPerNode=UNLIMITED MaxCPUsPerSocket=UNLIMITED
   Nodes=aswin-[01-08],compute-0-01,compute-1-05,compute-2-[01-08],compute-3-[01-08],compute-4-[01-08],emmanuel-01,gpu-3-01,gpu-4-[11-15],gpu-5-[01,11-12,21-28,31-32,41-44],gpu-6-[01-20],murai-01,whitehill-0-[01-02],zhong-0-[01-04]
   PriorityJobFactor=10 PriorityTier=10 RootOnly=NO ReqResv=NO OverSubscribe=NO
   OverTimeLimit=NONE PreemptMode=REQUEUE
   State=UP TotalCPUs=8524 TotalNodes=85 SelectTypeParameters=NONE
   JobDefaults=DefCpuPerGPU=2
   DefMemPerCPU=2048 MaxMemPerNode=UNLIMITED
   TRES=cpu=8488,mem=66478000M,node=85,billing=8488,gres/gpu=154,gres/gpumem=3833258311680
   ResumeTimeout=GLOBAL SuspendTimeout=GLOBAL SuspendTime=GLOBAL PowerDownOnIdle=NO

PartitionName=long
   AllowGroups=ALL DenyAccounts=courses,ch2650,che554,cs4341,cs525,cs539,cs541,cs595,ds504,rbe549,rbe595,cs545,ece545,ece545,cs3733,cs586,ph1110,ph1120,ph1140,cs534,cs534,cs568,cs568,cs568,rbe577,ds598,rbe4744,rbe577,cs553,cs553,ds501,ds553,ds551,cs551,cs547,ece33405,ece3405,rbe577,cs552,cs554,cs549,ece556,rbe594,rbe594,bcb699,cs542,cs3010,isp,ds5006,cs555,ds502,cs568,cs568,cs568,cs568,cs568,ece34
   AllocNodes=ALL Default=NO CpuBind=cores  QoS=long
   DefaultTime=3-00:00:00 DisableRootJobs=NO ExclusiveUser=NO ExclusiveTopo=NO GraceTime=0 Hidden=NO
   MaxNodes=UNLIMITED MaxTime=7-00:00:00 MinNodes=1 LLN=NO MaxCPUsPerNode=UNLIMITED MaxCPUsPerSocket=UNLIMITED
   Nodes=aswin-[01-08],compute-0-01,compute-1-05,compute-2-[01-08],compute-3-[01-08],compute-4-[01-08],emmanuel-01,gpu-3-01,gpu-4-[11-15],gpu-5-[01,21-28,41-44],gpu-6-[01-20],murai-01,whitehill-0-[01-02],zhong-0-[01-04]
   PriorityJobFactor=1 PriorityTier=1 RootOnly=NO ReqResv=NO OverSubscribe=NO
   OverTimeLimit=NONE PreemptMode=REQUEUE
   State=UP TotalCPUs=8012 TotalNodes=81 SelectTypeParameters=NONE
   JobDefaults=(null)
   DefMemPerCPU=2048 MaxMemPerNode=UNLIMITED
   TRES=cpu=7980,mem=62382000M,node=81,billing=7980,gres/gpu=130,gres/gpumem=3358664425472
   ResumeTimeout=GLOBAL SuspendTimeout=GLOBAL SuspendTime=GLOBAL PowerDownOnIdle=NO

PartitionName=quick
   AllowGroups=ALL DenyAccounts=courses DenyQos=scavenger
   AllocNodes=ALL Default=NO CpuBind=cores  QoS=quick
   DefaultTime=06:00:00 DisableRootJobs=NO ExclusiveUser=NO ExclusiveTopo=NO GraceTime=0 Hidden=NO
   MaxNodes=2 MaxTime=12:00:00 MinNodes=1 LLN=NO MaxCPUsPerNode=UNLIMITED MaxCPUsPerSocket=UNLIMITED
   Nodes=aswin-[01-08],compute-0-01,compute-1-05,compute-2-[01-08],compute-3-[01-08],compute-4-[01-08],emmanuel-01,gpu-3-01,gpu-4-[11-15],gpu-5-[01,11-12,21-28,31-32,41-44],gpu-6-[01-20],murai-01,whitehill-0-[01-02],zhong-0-[01-04]
   PriorityJobFactor=100 PriorityTier=10 RootOnly=NO ReqResv=NO OverSubscribe=NO
   OverTimeLimit=NONE PreemptMode=REQUEUE
   State=UP TotalCPUs=8524 TotalNodes=85 SelectTypeParameters=NONE
   JobDefaults=DefCpuPerGPU=2
   DefMemPerCPU=1024 MaxMemPerNode=UNLIMITED
   TRES=cpu=8488,mem=66478000M,node=85,billing=8488,gres/gpu=154,gres/gpumem=3833258311680
   ResumeTimeout=GLOBAL SuspendTimeout=GLOBAL SuspendTime=GLOBAL PowerDownOnIdle=NO

PartitionName=research
   AllowGroups=ALL AllowAccounts=turing-testing,vllm AllowQos=ALL
   AllocNodes=ALL Default=NO CpuBind=cores  QoS=N/A
   DefaultTime=1-00:00:00 DisableRootJobs=NO ExclusiveUser=NO ExclusiveTopo=NO GraceTime=0 Hidden=NO
   MaxNodes=UNLIMITED MaxTime=UNLIMITED MinNodes=1 LLN=NO MaxCPUsPerNode=UNLIMITED MaxCPUsPerSocket=UNLIMITED
   NodeSets=research
   Nodes=compute-0-01,compute-1-05,compute-2-[01-09],compute-3-[01-08],compute-4-[01-08],gpu-3-01,gpu-4-[11-15],gpu-5-[01,11-12,21-28,31-32,41-44],gpu-6-[01-20]
   PriorityJobFactor=10 PriorityTier=10 RootOnly=NO ReqResv=NO OverSubscribe=NO
   OverTimeLimit=NONE PreemptMode=REQUEUE
   State=UP TotalCPUs=7640 TotalNodes=70 SelectTypeParameters=NONE
   JobDefaults=DefCpuPerGPU=2
   DefMemPerCPU=1024 MaxMemPerNode=UNLIMITED
   TRES=cpu=7604,mem=60306000M,node=70,billing=7604,gres/gpu=144,gres/gpumem=3704409292800
   ResumeTimeout=GLOBAL SuspendTimeout=GLOBAL SuspendTime=GLOBAL PowerDownOnIdle=NO

PartitionName=scavenger
   AllowGroups=ALL AllowAccounts=turing-testing AllowQos=scavenger
   AllocNodes=ALL Default=NO CpuBind=cores  QoS=N/A
   DefaultTime=1-00:00:00 DisableRootJobs=NO ExclusiveUser=NO ExclusiveTopo=NO GraceTime=0 Hidden=NO
   MaxNodes=UNLIMITED MaxTime=UNLIMITED MinNodes=1 LLN=NO MaxCPUsPerNode=UNLIMITED MaxCPUsPerSocket=UNLIMITED
   NodeSets=research,academic,whitehill,zhong,murai,aswin,emmanuel
   Nodes=aswin-[01-08],compute-0-01,compute-1-05,compute-2-[01-09],compute-3-[01-08],compute-4-[01-08],emmanuel-01,gpu-3-01,gpu-4-[11-15,21-29],gpu-5-[01,11-12,21-28,31-32,41-44],gpu-6-[01-20],murai-01,testnode,whitehill-0-[01-02],zhong-0-[01-04]
   PriorityJobFactor=1 PriorityTier=1 RootOnly=NO ReqResv=NO OverSubscribe=NO
   OverTimeLimit=NONE PreemptMode=REQUEUE
   State=UP TotalCPUs=9836 TotalNodes=96 SelectTypeParameters=NONE
   JobDefaults=DefCpuPerGPU=2
   DefMemPerCPU=1024 MaxMemPerNode=UNLIMITED
   TRES=cpu=9800,mem=81475260M,node=96,billing=9800,gres/gpu=190,gres/gpumem=4065186545664
   ResumeTimeout=GLOBAL SuspendTimeout=GLOBAL SuspendTime=GLOBAL PowerDownOnIdle=NO

$ squeue -u mgeldokla -o %i %j %P %T %M %l %R %b
JOBID NAME PARTITION STATE TIME TIME_LIMIT NODELIST(REASON) TRES_PER_NODE
2799166_[19-51%10] q_design_runs long PENDING 0:00 8:00:00 (JobArrayTaskLimit) N/A
2798252_68 q_open3_runs long RUNNING 35:13 8:00:00 gpu-5-28 N/A
2798252_25 q_open3_runs long RUNNING 2:20:06 8:00:00 gpu-5-22 N/A
2798253 q_open3_collect long RUNNING 2:50:36 16:00:00 gpu-5-43 N/A
2798704_17 q_hwm2010_runs long RUNNING 34:12 16:00:00 gpu-6-16 N/A
2798704_16 q_hwm2010_runs long RUNNING 35:13 16:00:00 gpu-6-08 N/A
2798550 q_hwm2010_collect long RUNNING 2:50:36 1-08:00:00 gpu-6-04 N/A
2799166_18 q_design_runs long RUNNING 5:42 8:00:00 gpu-6-04 N/A
2799166_15 q_design_runs long RUNNING 7:13 8:00:00 gpu-5-28 N/A
2799166_16 q_design_runs long RUNNING 7:13 8:00:00 gpu-6-08 N/A
2799166_17 q_design_runs long RUNNING 7:13 8:00:00 gpu-6-08 N/A
2799166_14 q_design_runs long RUNNING 7:44 8:00:00 gpu-6-08 N/A
2799166_13 q_design_runs long RUNNING 8:45 8:00:00 gpu-6-08 N/A
2799166_12 q_design_runs long RUNNING 9:15 8:00:00 gpu-6-05 N/A
2799166_11 q_design_runs long RUNNING 13:19 8:00:00 gpu-6-16 N/A
2799166_10 q_design_runs long RUNNING 15:21 8:00:00 gpu-6-16 N/A
2798548 q_design_collect long RUNNING 3:27:12 22:00:00 compute-3-07 N/A
2798552 q_drain1_collect long RUNNING 3:27:12 2-00:00:00 compute-3-07 N/A
2798554 q_ladder_collect long RUNNING 3:27:12 2-00:00:00 compute-3-07 N/A
2799101 mfw_guard short PENDING 0:00 15:00 (BeginTime) N/A
2799386 flood_queue short PENDING 0:00 45:00 (BeginTime) N/A
2799387_[0-7] q_fcd3_forecast_d3_2026121818 short PENDING 0:00 3:00:00 (Priority) gres/gpu:1
2799388_7 q_fcd3_forecast_d3_2026121818_post short PENDING 0:00 8:00:00 (Dependency) N/A
2799388_6 q_fcd3_forecast_d3_2026121818_post short PENDING 0:00 8:00:00 (Dependency) N/A
2799388_5 q_fcd3_forecast_d3_2026121818_post short PENDING 0:00 8:00:00 (Dependency) N/A
2799388_4 q_fcd3_forecast_d3_2026121818_post short PENDING 0:00 8:00:00 (Dependency) N/A
2799388_3 q_fcd3_forecast_d3_2026121818_post short PENDING 0:00 8:00:00 (Dependency) N/A
2799388_2 q_fcd3_forecast_d3_2026121818_post short PENDING 0:00 8:00:00 (Dependency) N/A
2799388_1 q_fcd3_forecast_d3_2026121818_post short PENDING 0:00 8:00:00 (Dependency) N/A
2799388_0 q_fcd3_forecast_d3_2026121818_post short PENDING 0:00 8:00:00 (Dependency) N/A
2799389 q_diag_open2_feb24 short RUNNING 1:38 30:00 compute-2-08 N/A
array tasks expanded: 70, job records: 31
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2799101 short     mgeldokl      60793          0        509      59279          5       1000
        2799166 long      mgeldokl      59691          0        306      59279          6        100
        2799386 short     mgeldokl      60293          0          9      59279          5       1000
        2799387 short     mgeldokl      60291          0          7      59279          6       1000
        2799388 short     mgeldokl      60291          0          7      59279          6       1000
        2799390 short     mgeldokl      60291          0          7      59279          6       1000
        2799391 short     mgeldokl      60291          0          7      59279          6       1000
        2799392 short     mgeldokl      60291          0          7      59279          6       1000
        2799393 short     mgeldokl      60291          0          7      59279          6       1000
        2799394 short     mgeldokl      60291          0          7      59279          6       1000
        2799395 short     mgeldokl      60291          0          7      59279          6       1000
        2799396 short     mgeldokl      60291          0          7      59279          6       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G mixed
      4 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G mixed-
      7 aswin-02 EPYC-7543 (null) reserved
      3 compute-2-03 EPYC-7543,AMD (null) allocated
      1 compute-2-01 EPYC-7543,AMD (null) mixed-
      3 compute-2-02 EPYC-7543,AMD (null) mixed@
      1 compute-2-05 EPYC-7543,AMD (null) planned
      8 compute-3-01 EPYC-9654,AMD (null) mixed@
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G mixed-
      2 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G mixed-
      1 compute-4-03 Intel,6767P (null) allocated
      1 compute-4-07 Intel,6767P (null) mixed
      5 compute-4-01 Intel,6767P (null) mixed@
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G reserved
      3 gpu-5-42 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G allocated
      1 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G allocated@
      1 gpu-5-25 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G drained
      5 gpu-5-22 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed-
      2 gpu-5-24 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed@
      4 gpu-6-03 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G allocated
      1 gpu-6-06 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G allocated@
      1 gpu-6-17 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G draining
      9 gpu-6-01 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed-
      5 gpu-6-02 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed@
      1 $ sinfo -N -p short -o %N %f %G %T --noheader
$ squeue -p short -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2589697 zhuang5 158888 N/A Dependency
2782318 egsmith 72118 gres/gpu:1 Dependency
2782317 egsmith 72118 gres/gpu:1 Dependency
2782316 egsmith 72118 gres/gpu:1 Dependency
2782315 egsmith 72118 gres/gpu:1 Dependency
2782314 egsmith 72118 gres/gpu:1 Dependency
2782313 egsmith 72118 gres/gpu:1 Dependency
2782312 egsmith 72118 gres/gpu:1 Dependency
2782311 egsmith 72118 gres/gpu:1 Dependency
2782306 egsmith 72118 gres/gpu:1 Dependency
2782305 egsmith 72118 gres/gpu:1 Dependency
2782304 egsmith 72118 gres/gpu:1 Dependency
2782303 egsmith 72118 gres/gpu:1 Dependency
2782302 egsmith 72118 gres/gpu:1 Dependency
2782301 egsmith 72118 gres/gpu:1 Dependency
2782300 egsmith 72118 gres/gpu:1 Dependency
2782299 egsmith 72118 gres/gpu:1 Dependency
2792123_[0-2,6-11] rvwani 68023 gres/gpu:1 Priority,BeginTime
2792126_[0,3-11] rvwani 68022 gres/gpu:4 QOSMaxGRESPerUser
2794970 asreeram 64808 gres/gpu:rtx_pro_6000_b:1 QOSMaxGRESPerUser
2794974 asreeram 64808 gres/gpu:rtx_pro_6000_b:1 QOSMaxGRESPerUser
2794975 asreeram 64808 gres/gpu:rtx_pro_6000_b:1 QOSMaxGRESPerUser
2794979 asreeram 64808 gres/gpu:rtx_pro_6000_b:1 QOSMaxGRESPerUser
2794980 asreeram 64808 gres/gpu:rtx_pro_6000_b:1 QOSMaxGRESPerUser
2794984 asreeram 64808 gres/gpu:rtx_pro_6000_b:1 QOSMaxGRESPerUser
2794985 asreeram 64808 gres/gpu:rtx_pro_6000_b:1 QOSMaxGRESPerUser
2794989 asreeram 64808 gres/gpu:rtx_pro_6000_b:1 QOSMaxGRESPerUser
2794990 asreeram 64808 gres/gpu:rtx_pro_6000_b:1 QOSMaxGRESPerUser
2794994 asreeram 64808 gres/gpu:rtx_pro_6000_b:1 QOSMaxGRESPerUser
2794995 asreeram 64808 gres/gpu:rtx_pro_6000_b:1 QOSMaxGRESPerUser
2794999 asreeram 64808 gres/gpu:rtx_pro_6000_b:1 QOSMaxGRESPerUser
2795000 asreeram 64808 gres/gpu:rtx_pro_6000_b:1 QOSMaxGRESPerUser
2794981 asreeram 64808 gres/gpu:L40S:1 QOSMaxGRESPerUser
2794982 asreeram 64808 gres/gpu:L40S:1 QOSMaxGRESPerUser
2794983 asreeram 64808 gres/gpu:L40S:1 QOSMaxGRESPerUser
2794986 asreeram 64808 gres/gpu:L40S:1 QOSMaxGRESPerUser
2794987 asreeram 64808 gres/gpu:L40S:1 QOSMaxGRESPerUser
2794988 asreeram 64808 gres/gpu:L40S:1 QOSMaxGRESPerUser
2794991 asreeram 64808 gres/gpu:L40S:1 QOSMaxGRESPerUser
2794992 asreeram 64808 gres/gpu:L40S:1 QOSMaxGRESPerUser
2794993 asreeram 64808 gres/gpu:L40S:1 QOSMaxGRESPerUser
2794996 asreeram 64808 gres/gpu:L40S:1 QOSMaxGRESPerUser
2794997 asreeram 64808 gres/gpu:L40S:1 QOSMaxGRESPerUser
2794998 asreeram 64808 gres/gpu:L40S:1 QOSMaxGRESPerUser
2795001 asreeram 64808 gres/gpu:L40S:1 QOSMaxGRESPerUser
2795002 asreeram 64808 gres/gpu:L40S:1 QOSMaxGRESPerUser
2795003 asreeram 64808 gres/gpu:L40S:1 QOSMaxGRESPerUser
2798035_[14-19%10] yzhao19 63353 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G Priority
2798037_[0-9%10] yzhao19 63353 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G Dependency
2798036 yzhao19 63353 N/A Dependency
2788647_[0] egsmith 63051 gres/gpu:1 Dependency
2788646_[0] egsmith 63051 gres/gpu:1 Dependency
2798443 mataeikachooei 61533 gres/gpu:1 Priority
2798444 mataeikachooei 61533 gres/gpu:1 Priority
2798445 mataeikachooei 61533 gres/gpu:1 Priority
2798446 mataeikachooei 61533 gres/gpu:1 Priority
2798447 mataeikachooei 61533 gres/gpu:1 Priority
2798448 mataeikachooei 61533 gres/gpu:1 Priority
2798449 mataeikachooei 61533 gres/gpu:1 Priority
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2799143 mttimko 52883 N/A BeginTime
2799286 sbalamurugan 13961 gres/gpu:1 Dependency
2799285 sbalamurugan 13961 gres/gpu:1 Dependency
2798727 zqi 4464 N/A None
2798728 zqi 4464 N/A None
2798729 zqi 4464 N/A None
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
     24 N/A gpu-5-22
     23 N/A gpu-5-21
     20 N/A gpu-5-41
     20 N/A compute-2-04
     19 N/A compute-2-02
     13 N/A gpu-5-23
     11 N/A gpu-5-27
     11 N/A gpu-5-24
      9 N/A gpu-5-44
      9 N/A compute-2-08
      8 N/A gpu-5-43
      7 N/A gpu-6-01
      7 N/A gpu-5-42
      7 N/A compute-2-01
      5 N/A gpu-5-26
      4 gres/gpu:1 gpu-5-42
      4 gres/gpu:1 gpu-4-12
      4 gres/gpu:1 gpu-4-11
      4 N/A gpu-6-05
      4 N/A gpu-6-04
      4 N/A compute-2-07
      3 gres/gpu:1 gpu-5-44
      3 gres/gpu:1 gpu-5-11
      3 gres/gpu:1 gpu-4-14
      3 N/A gpu-5-28
      2 gres/gpu:rtx_pro_6000_b:1 gpu-6-17
      2 gres/gpu:rtx_pro_6000_b:1 gpu-6-16
      2 gres/gpu:rtx_pro_6000_b:1 gpu-6-11
      2 gres/gpu:rtx_pro_6000_b:1 gpu-6-08
      2 gres/gpu:L40S:1 gpu-5-28
$ sinfo -p short -N -o %N %G %C %T --noheader
aswin-02 (null) 0/64/0/64 reserved
aswin-03 (null) 0/64/0/64 reserved
aswin-04 (null) 0/64/0/64 reserved
aswin-05 (null) 0/64/0/64 reserved
aswin-06 (null) 0/64/0/64 reserved
aswin-07 (null) 0/64/0/64 reserved
aswin-08 (null) 0/64/0/64 reserved
compute-2-01 (null) 60/4/0/64 mixed-
compute-2-02 (null) 55/9/0/64 mixed@
compute-2-03 (null) 64/0/0/64 allocated
compute-2-04 (null) 40/24/0/64 mixed@
compute-2-05 (null) 0/64/0/64 planned
compute-2-06 (null) 59/5/0/64 mixed@
compute-2-07 (null) 64/0/0/64 allocated
compute-2-08 (null) 64/0/0/64 allocated
compute-3-01 (null) 79/113/0/192 mixed@
compute-3-02 (null) 184/8/0/192 mixed@
compute-3-03 (null) 106/86/0/192 mixed@
compute-3-04 (null) 184/8/0/192 mixed@
compute-3-05 (null) 24/168/0/192 mixed@
compute-3-06 (null) 136/56/0/192 mixed@
compute-3-07 (null) 191/1/0/192 mixed@
compute-3-08 (null) 184/8/0/192 mixed@
compute-4-01 (null) 67/61/0/128 mixed@
compute-4-02 (null) 65/63/0/128 mixed@
compute-4-03 (null) 128/0/0/128 allocated
compute-4-05 (null) 2/126/0/128 mixed@
compute-4-06 (null) 1/127/0/128 mixed@
compute-4-07 (null) 40/88/0/128 mixed
compute-4-08 (null) 98/30/0/128 mixed@
gpu-4-11 gpu:A100:4,gpumem:no_consume:80G 44/20/0/64 mixed-
gpu-4-12 gpu:A100:4,gpumem:no_consume:80G 44/20/0/64 mixed-
gpu-4-14 gpu:A100:4,gpumem:no_consume:80G 50/14/0/64 mixed-
gpu-4-15 gpu:A100:4,gpumem:no_consume:80G 37/27/0/64 mixed-
gpu-5-11 gpu:H100:4(S:0-1),gpumem:no_consume:80G 56/72/0/128 mixed-
gpu-5-21 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96/0/0/96 allocated@
gpu-5-22 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 94/2/0/96 mixed-
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 94/2/0/96 mixed-
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 90/6/0/96 mixed@
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 drained
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 80/16/0/96 mixed-
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 90/6/0/96 mixed@
gpu-5-28 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 92/4/0/96 mixed-
gpu-5-31 gpu:H200:8(S:0-1),gpumem:no_consume:141G 48/80/0/128 mixed-
gpu-5-32 gpu:H200:8(S:0-1),gpumem:no_consume:141G 32/96/0/128 mixed-
gpu-5-41 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 94/2/0/96 mixed-
gpu-5-42 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96/0/0/96 allocated
gpu-5-43 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96/0/0/96 allocated
gpu-5-44 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96/0/0/96 allocated
gpu-6-01 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 72/24/0/96 mixed-
gpu-6-02 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 72/24/0/96 mixed@
gpu-6-03 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96/0/0/96 allocated
gpu-6-04 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 92/4/0/96 mixed@
gpu-6-05 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 80/16/0/96 mixed@
gpu-6-06 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96/0/0/96 allocated@
gpu-6-07 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed@
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96/0/0/96 allocated
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 48/48/0/96 mixed-
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed-
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 6/90/0/96 mixed-
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed@
gpu-6-14 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96/0/0/96 allocated
gpu-6-15 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 74/22/0/96 mixed-
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96/0/0/96 allocated
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 88/0/8/96 draining
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 92/4/0/96 mixed-
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 92/4/0/96 mixed-
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 48/48/0/96 mixed-
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 0/96/0/96 reserved
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 26/86/0/112 mixed
```

## sacct 2798095

```
$ sacct -P -j 2798095 --format=JobID,JobName%30,Partition,State,ExitCode,Submit,Start,End,Elapsed,MaxRSS,ReqMem,AllocTRES%60,NodeList
JobID|JobName|Partition|State|ExitCode|Submit|Start|End|Elapsed|MaxRSS|ReqMem|AllocTRES|NodeList
2798095_0|q_open2_runs|long|COMPLETED|0:0|2026-12-18T10:49:17|2026-12-18T12:32:44|2026-12-18T13:42:40|01:09:56||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-04
2798095_0.batch|batch||COMPLETED|0:0|2026-12-18T12:32:44|2026-12-18T12:32:44|2026-12-18T13:42:40|01:09:56|11272088K||cpu=16,mem=64G,node=1|compute-2-04
2798095_1|q_open2_runs|long|COMPLETED|0:0|2026-12-18T10:49:17|2026-12-18T12:32:44|2026-12-18T12:57:23|00:24:39||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-01
2798095_1.batch|batch||COMPLETED|0:0|2026-12-18T12:32:44|2026-12-18T12:32:44|2026-12-18T12:57:23|00:24:39|5440348K||cpu=16,mem=64G,node=1|compute-2-01
2798095_2|q_open2_runs|long|COMPLETED|0:0|2026-12-18T10:49:17|2026-12-18T12:32:44|2026-12-18T12:56:27|00:23:43||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-01
2798095_2.batch|batch||COMPLETED|0:0|2026-12-18T12:32:44|2026-12-18T12:32:44|2026-12-18T12:56:27|00:23:43|5474108K||cpu=16,mem=64G,node=1|compute-2-01
2798095_3|q_open2_runs|long|COMPLETED|0:0|2026-12-18T10:49:17|2026-12-18T12:32:44|2026-12-18T12:59:34|00:26:50||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-01
2798095_3.batch|batch||COMPLETED|0:0|2026-12-18T12:32:44|2026-12-18T12:32:44|2026-12-18T12:59:34|00:26:50|5714148K||cpu=16,mem=64G,node=1|compute-2-01
2798095_4|q_open2_runs|long|COMPLETED|0:0|2026-12-18T10:49:17|2026-12-18T12:32:44|2026-12-18T13:13:46|00:41:02||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-02
2798095_4.batch|batch||COMPLETED|0:0|2026-12-18T12:32:44|2026-12-18T12:32:44|2026-12-18T13:13:46|00:41:02|5696548K||cpu=16,mem=64G,node=1|compute-2-02
2798095_5|q_open2_runs|long|FAILED|1:0|2026-12-18T10:49:17|2026-12-18T12:32:44|2026-12-18T12:37:35|00:04:51||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-02
2798095_5.batch|batch||FAILED|1:0|2026-12-18T12:32:44|2026-12-18T12:32:44|2026-12-18T12:37:35|00:04:51|1218552K||cpu=16,mem=64G,node=1|compute-2-02
2798095_6|q_open2_runs|long|COMPLETED|0:0|2026-12-18T10:49:17|2026-12-18T12:32:44|2026-12-18T13:03:00|00:30:16||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-02
2798095_6.batch|batch||COMPLETED|0:0|2026-12-18T12:32:44|2026-12-18T12:32:44|2026-12-18T13:03:00|00:30:16|5440892K||cpu=16,mem=64G,node=1|compute-2-02
```

## work folder open_a2_v1/open2_ev20260224w2_base

```
$ du -sh /home/mgeldokla/scratch/lisflood/open_a2_v1/open2_ev20260224w2_base
3.0K	/home/mgeldokla/scratch/lisflood/open_a2_v1/open2_ev20260224w2_base
```

## tail inlets_2798095_5.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2798095_5.out
-rw-r--r-- 1 mgeldokla mgeldokla 3582 Dec 18 12:37 /home/mgeldokla/mass-flood-watch/inlets_2798095_5.out
$ tail -n 120 /home/mgeldokla/mass-flood-watch/inlets_2798095_5.out
code a82b0dd13773b62a96a6002d635f147e1f6e8637 in /home/mgeldokla/scratch/lisflood/code_a82b0dd13773b62a96a6002d635f147e1f6e8637
== task 5: open2_ev20260224w2_base (ev20260224w2, base) box 159000,876000,179000,896000 hours 48
BOX=159000,876000,179000,896000
HOURS=48
LF_CHAN_ENFORCE=1
LF_CN_AMC=II
LF_CN_SCALE=0.88
LF_INFIL_MMH=2
LF_LOSS=cn
LF_NOTCH_FIX=1
LF_PARITY=1
LF_PHASE=1
LF_QOUT=1
LF_VOUT=1
NAME=open2_ev20260224w2_base
RES=20
RESULTS_ROOT=open_a2_v1
STORM=ev20260224w2
CPU build /home/mgeldokla/scratch/lisflood/build_cpu/lisflood
12:33:50 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
{'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}

real	3m44.926s
user	2m47.386s
sys	0m47.586s
12:33:50 w9 LISFLOOD-FP benchmark: ev20260224w2_proto_open2_ev20260224w2_base box (159000.0, 876000.0, 179000.0, 896000.0) res 20.0 m, 48 h from 2026-02-22T17:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
12:33:50 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
12:33:51 probe: {'quadrants': {'NW': 0.05369, 'NE': 0.00894, 'SW': 0.00894, 'SE': 0.00031}, 'flip_y': False, 'flip_x': False, 'scale': 1.0, 'probe_B_ratio': 1.0, 'convention': 'forward'}
12:33:51 elevation: 4 tiles of 10 m
12:33:51 edges (raw DEM at RES): N: nan 0, z 140.0..387.7, median 268.6, >1 m below inner 146 | S: nan 0, z 143.3..301.8, median 206.9, >1 m below inner 143 | W: nan 0, z 189.7..270.0, median 230.4, >1 m below inner 456 | E: nan 0, z 107.5..229.5, median 126.5, >1 m below inner 226
12:33:51 row 0 (north edge) every 20th cell: 227.4 270.4 270.4 307.2 298.9 268.9 267.2 287.9 307.0 304.4 343.1 316.8 316.9 335.9 333.3 362.9 362.5 341.4 342.6 386.1 369.8 353.5 300.5 290.1 228.2 272.7 320.3 320.1 314.7 254.2 254.3 235.9 229.1 246.8 241.5 212.7 195.4 195.8 213.2 185.1 174.5 178.1 201.1 215.0 196.9 153.8 155.0 156.1 180.1 148.2
12:33:51 row 1 every 20th cell: 227.4 270.8 269.1 306.1 297.4 268.1 266.0 285.1 304.0 304.4 342.3 316.8 317.1 335.5 333.4 362.6 362.1 341.7 343.6 387.7 369.4 352.7 302.8 292.4 228.2 266.9 319.5 321.7 313.7 254.8 254.8 235.9 226.3 247.1 242.7 214.2 191.7 194.5 213.2 184.7 172.6 178.0 201.2 214.8 197.1 153.8 153.1 154.0 178.6 147.2
12:33:51 grid 1000 x 1000 = 1.00 M cells at 20 m; sea 0.0%
12:33:52 NLCD impervious: 4/4 tiles, mean 14.2% paved
12:33:53 channels: 64,357 cells burnt, mean 0.08 m (volume-equivalent)
12:33:53 crossings: 1117 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 390 notches joined to their outlet (764 cells)
12:33:55 LF_CHAN_ENFORCE=1: 11,642 of 67,796 channel cells lowered (mean 0.69 m, max 9.92 m, cap 10.0 m), 34 corner steps closed
12:33:56 depressions (4-connected): 18,233 cells carved (mean 0.32 m, max 3.96 m), 95 basins deeper than the cap kept, 2s
12:33:56 LF_LOSS=cn: AMC II, mean CN 64.3 (HSG A-D + NLCD impervious)
12:37:35 LF_PHASE: 100.0% of the precipitation frozen (max 41.1 mm water as snow), min 2 m temperature -6.2 C; 0 of 25 wet hours without a temperature (kept as rain)
12:37:35 rain: max 0 mm, mean 0 mm over 48 h; missing []
no rain data at all; refusing to run a dry storm
FAILED: w9
```

## tail $LF_WORK/open_a2_v1/open2_ev20260224w2_base/w9_tail.txt

```
missing (or name refused): open_a2_v1/open2_ev20260224w2_base/w9_tail.txt
```
