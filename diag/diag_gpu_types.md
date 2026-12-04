# Turing diagnostics: diag_gpu_types

2026-12-04T11:35:37Z on compute-2-07.int.turing.wpi.edu, job 2660761, repo aba54ab0e

## disk and quota

```
$ df -h /home/mgeldokla /home/mgeldokla/scratch /home/mgeldokla/scratch/lisflood
Filesystem                                                                                                                                                        Size  Used Avail Use% Mounted on
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/home/1c0b431a-0173-438f-85b5-1dfe3ac805cc     1.8P  1.2P  623T  66% /home
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  623T  66% /scratch
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  623T  66% /scratch
$ readlink -f /home/mgeldokla/scratch
/scratch/mgeldokla
$ quota -s
timeout: failed to run command 'quota': Permission denied
$ bash -c du -sh /home/mgeldokla/scratch/lisflood/* 2>/dev/null | sort -h | tail -n 50
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn80_i20_n
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn80_i38_c
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn80_i38_n
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn84_i13_c
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn84_i13_n
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn84_i20_c
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn84_i20_n
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn84_i38_c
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
22G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_a_m1114z
23G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_a_m1112z
26G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_a_m1106z
27G	/home/mgeldokla/scratch/lisflood/run_sep2021_proto_d3_sep2021_t2
27G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_d3_sep2023_20m
27G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_d3_sep2023_p
27G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_d3_sep2023_t2
29G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_a_m1100z
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_18z_nb10p90
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_18z_nb20p75
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_18z_raw
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_sep2023_18z
34G	/home/mgeldokla/scratch/lisflood/amcnwm_v1
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120406_m1
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120406_m2
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120406_m3
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120406_m4
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120406_m5
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120406_m6
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120406_m7
41G	/home/mgeldokla/scratch/lisflood/inlets_v1
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_any
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_t2
$ du -sh /home/mgeldokla/scratch/lisflood
6.7T	/home/mgeldokla/scratch/lisflood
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
short* up 1-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
short* up 1-00:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
short* up 1-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
short* up 1-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
short* up 1-00:00:00 30 (null) 64+ 512000+
short* up 1-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
short* up 1-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
long up 7-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
long up 7-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
long up 7-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
long up 7-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
long up 7-00:00:00 30 (null) 64+ 512000+
long up 7-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
long up 7-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
quick up 12:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
quick up 12:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
quick up 12:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
quick up 12:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
quick up 12:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
quick up 12:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
quick up 12:00:00 30 (null) 64+ 512000+
quick up 12:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
quick up 12:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
research up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
research up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
research up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
research up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
research up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
research up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
research up infinite 24 (null) 64+ 512000+
scavenger up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
scavenger up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
scavenger up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
scavenger up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
scavenger up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
scavenger up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
scavenger up infinite 31 (null) 64+ 512000+
scavenger up infinite 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
scavenger up infinite 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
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
2600464 q_dm_sep2022_vp_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2660695 flood_queue short PENDING 0:00 20:00 (BeginTime) N/A
2655898_7 q_fcd3_forecast_d3_2026120406_post short RUNNING 46:28 8:00:00 compute-4-07 N/A
2655898_6 q_fcd3_forecast_d3_2026120406_post short RUNNING 47:29 8:00:00 compute-4-06 N/A
2655898_5 q_fcd3_forecast_d3_2026120406_post short RUNNING 1:06:16 8:00:00 compute-2-02 N/A
2655898_3 q_fcd3_forecast_d3_2026120406_post short RUNNING 1:21:31 8:00:00 compute-2-04 N/A
2655898_4 q_fcd3_forecast_d3_2026120406_post short RUNNING 1:21:31 8:00:00 compute-3-01 N/A
2655898_2 q_fcd3_forecast_d3_2026120406_post short RUNNING 1:23:33 8:00:00 compute-3-01 N/A
2655898_1 q_fcd3_forecast_d3_2026120406_post short RUNNING 1:42:52 8:00:00 compute-2-02 N/A
2660761 q_diag_gpu_types short RUNNING 0:14 30:00 compute-2-07 N/A
array tasks expanded: 10, job records: 10
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2600464 short     mgeldokl     120026          0      52716      66305          6       1000
        2660695 short     mgeldokl      67310          0          0      66305          5       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G reserved
      4 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G mixed-
      7 aswin-02 EPYC-7543 (null) reserved
      2 compute-2-02 EPYC-7543,AMD (null) allocated
      6 compute-2-01 EPYC-7543,AMD (null) mixed
      8 compute-3-01 EPYC-9654,AMD (null) mixed
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G mixed-
      2 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G mixed-
      7 compute-4-01 Intel,6767P (null) mixed
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G reserved
     12 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed-
      1 gpu-6-17 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G draining
      1 gpu-6-06 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed
     18 gpu-6-01 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed-
      1 gpu-3-01 V100 gpu:V100:10(S:0-1),gpumem:no_consume:32G drained
      1 $ sinfo -N -p short -o %N %f %G %T --noheader
$ squeue -p short -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2413510 ttjokro 173416 N/A DependencyNeverSatisfied
2210407 zhuang5 157902 N/A DependencyNeverSatisfied
2210346 zhuang5 157902 N/A DependencyNeverSatisfied
2422034 bluitel 145465 N/A DependencyNeverSatisfied
2589697 zhuang5 128730 N/A Dependency
2600464 mgeldokla 120026 N/A DependencyNeverSatisfied
2426714 aakarande 107239 N/A DependencyNeverSatisfied
2426715 aakarande 107237 N/A Dependency
2426647 aakarande 107237 N/A DependencyNeverSatisfied
2639607 vajagadeesh 78905 N/A DependencyNeverSatisfied
2639732 vajagadeesh 78871 N/A DependencyNeverSatisfied
2639864 vajagadeesh 78811 N/A DependencyNeverSatisfied
2641633 vajagadeesh 78241 N/A DependencyNeverSatisfied
2644072 vajagadeesh 77387 N/A DependencyNeverSatisfied
2618167_[0-3,5-7] rvwani 77298 gres/gpu:4 Resources,Priority
2596010_11 rvwani 75752 gres/gpu:4 Priority
2650729 ffteixeira 75623 N/A Dependency
2650725 ffteixeira 75622 N/A Dependency
2650724 ffteixeira 75622 N/A Dependency
2632058 wzhao8 75418 gres/gpu:1,gres/gpumem:44G Priority
2596010_13 rvwani 74525 gres/gpu:4 Priority
2660568 vajagadeesh 73462 N/A Dependency
2654631_[15-24%10] ynooran 69927 gres/gpu:1 JobArrayTaskLimit
2654634_[0-24%10] ynooran 69927 gres/gpu:1 Dependency
2654633_[0-24%10] ynooran 69927 gres/gpu:1 Dependency
2654632_[0-24%10] ynooran 69927 gres/gpu:1 Dependency
2626647_[5-11] rvwani 68240 gres/gpu:1 Priority
2651481 wzhao8 67342 N/A Dependency
2651476 wzhao8 67342 N/A Dependency
2660695 mgeldokla 67310 N/A BeginTime
2645004 mataeikachooei 64090 gres/gpu:4 Priority
2645003 mataeikachooei 64090 gres/gpu:4 Priority
2645002 mataeikachooei 64090 gres/gpu:4 Priority
2645001 mataeikachooei 64090 gres/gpu:4 Priority
2623115 egsmith 61383 gres/gpu:1 Dependency
2652290 lxu7 60290 gres/gpu:1,gres/gpumem:80G Priority
2652289 lxu7 60290 gres/gpu:1,gres/gpumem:80G Priority
2652288 lxu7 60290 gres/gpu:1,gres/gpumem:80G Priority
2652286 lxu7 60290 gres/gpu:1,gres/gpumem:80G Priority
2652287 lxu7 60290 gres/gpu:1,gres/gpumem:80G Priority
2652284 lxu7 60290 gres/gpu:1,gres/gpumem:80G Priority
2652285 lxu7 60290 gres/gpu:1,gres/gpumem:80G Priority
2651820 cmdaniel 50064 gres/gpu:A100:1 Priority
2656064_[2-4%2] yguan2 47123 gres/gpu:1 JobArrayTaskLimit
2615758 xzeng4 41899 N/A Dependency
2618870 oiguest 26432 gres/gpu:1 Dependency
2618869 oiguest 26432 gres/gpu:1 Dependency
2618868 oiguest 26432 gres/gpu:1 Dependency
2618867 oiguest 26432 gres/gpu:1 Dependency
2618866 oiguest 26432 gres/gpu:1 DependencyNeverSatisfied
2646083 ajamali 24723 gres/gpu:H200:1 Priority
2647938 ajamali 24249 gres/gpu:H200:1 Priority
2653747 ajamali 23019 gres/gpu:H200:1 Priority
2653956 ajamali 22987 gres/gpu:H200:1 Priority
2654647 ajamali 22842 gres/gpu:H200:1 Priority
2655155 ajamali 22749 gres/gpu:H200:1 Priority
2655255 ajamali 22728 gres/gpu:H200:1 Priority
2655333 ajamali 22716 gres/gpu:H200:1 Priority
2633945_[1-4] tdappenzeller 22320 gres/gpu:1,gres/gpumem:140G Priority
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2654640 ynooran 78927 N/A Dependency
2654636 ynooran 78927 N/A Dependency
2645904 wzhao8 77717 gres/gpu:1,gres/gpumem:43G QOSMaxGRESPerUser
2645989 wzhao8 77702 gres/gpu:1,gres/gpumem:33G QOSMaxGRESPerUser
2646002 wzhao8 77701 gres/gpu:1,gres/gpumem:44G QOSMaxGRESPerUser
2646129 wzhao8 77623 gres/gpu:1,gres/gpumem:44G QOSMaxGRESPerUser
2646247 wzhao8 77608 gres/gpu:1,gres/gpumem:44G QOSMaxGRESPerUser
2651458 wzhao8 76347 gres/gpu:1 Nodes required for job are DOWN, DRAINED or reserved for jobs in higher priority partitions
2651480 wzhao8 76342 gres/gpu:L40S:1 Dependency
2628224 pbaskar 25359 gres/gpu:L40S:1 Dependency
2647915 cgaddipati 7926 gres/gpu:rtx_pro_6000_b:1 Priority
2647913 cgaddipati 7926 gres/gpu:rtx_pro_6000_b:1 Priority
2647911 cgaddipati 7926 gres/gpu:rtx_pro_6000_b:1 Priority
2647909 cgaddipati 7926 gres/gpu:rtx_pro_6000_b:1 Priority
2647901 cgaddipati 7926 gres/gpu:rtx_pro_6000_b:1 Priority
2647907 cgaddipati 7926 gres/gpu:rtx_pro_6000_b:1 Priority
2647900 cgaddipati 7926 gres/gpu:rtx_pro_6000_b:1 Priority
2647899 cgaddipati 7926 gres/gpu:rtx_pro_6000_b:1 Priority
2647916 cgaddipati 7926 gres/gpu:rtx_pro_6000_b:1 Dependency
2647914 cgaddipati 7926 gres/gpu:rtx_pro_6000_b:1 Dependency
2647912 cgaddipati 7926 gres/gpu:rtx_pro_6000_b:1 Dependency
2647910 cgaddipati 7926 gres/gpu:rtx_pro_6000_b:1 Dependency
2647908 cgaddipati 7926 gres/gpu:rtx_pro_6000_b:1 Dependency
2647906 cgaddipati 7926 gres/gpu:rtx_pro_6000_b:1 Dependency
2647905 cgaddipati 7926 gres/gpu:rtx_pro_6000_b:1 Dependency
2647904 cgaddipati 7926 gres/gpu:rtx_pro_6000_b:1 Dependency
2647903 cgaddipati 7926 gres/gpu:rtx_pro_6000_b:1 Dependency
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
     20 N/A compute-2-01
      6 N/A compute-2-08
      5 N/A compute-2-04
      4 N/A compute-3-03
      4 N/A compute-3-01
      4 N/A compute-2-07
      3 gres/gpu:1,gres/gpumem:80G gpu-4-14
      3 gres/gpu:1 gpu-5-42
      3 gres/gpu:1 gpu-4-11
      3 N/A compute-4-06
      3 N/A compute-4-01
      3 N/A compute-3-08
      3 N/A compute-3-02
      2 gres/gpu:1,gres/gpumem:46G gpu-5-41
      2 gres/gpu:1,gres/gpumem:46G gpu-5-21
      2 gres/gpu:1,gres/gpumem:45G gpu-5-26
      2 gres/gpu:1 gpu-6-19
      2 gres/gpu:1 gpu-6-16
      2 gres/gpu:1 gpu-6-15
      2 gres/gpu:1 gpu-6-02
      2 gres/gpu:1 gpu-5-43
      2 gres/gpu:1 gpu-5-32
      2 gres/gpu:1 gpu-5-27
      2 gres/gpu:1 gpu-5-24
      2 gres/gpu:1 gpu-5-23
      2 gres/gpu:1 gpu-5-22
      2 gres/gpu:1 gpu-5-11
      2 gres/gpu:1 gpu-4-15
      2 gres/gpu:1 gpu-4-12
      2 N/A compute-4-07
$ sinfo -p short -N -o %N %G %C %T --noheader
aswin-02 (null) 0/64/0/64 reserved
aswin-03 (null) 0/64/0/64 reserved
aswin-04 (null) 0/64/0/64 reserved
aswin-05 (null) 0/64/0/64 reserved
aswin-06 (null) 0/64/0/64 reserved
aswin-07 (null) 0/64/0/64 reserved
aswin-08 (null) 0/64/0/64 reserved
compute-2-01 (null) 60/4/0/64 completing
compute-2-02 (null) 64/0/0/64 allocated
compute-2-03 (null) 21/43/0/64 mixed
compute-2-04 (null) 63/1/0/64 mixed
compute-2-05 (null) 64/0/0/64 allocated
compute-2-06 (null) 48/16/0/64 mixed
compute-2-07 (null) 40/24/0/64 mixed
compute-2-08 (null) 58/6/0/64 mixed
compute-3-01 (null) 148/44/0/192 mixed
compute-3-02 (null) 120/72/0/192 mixed
compute-3-03 (null) 160/32/0/192 mixed
compute-3-04 (null) 48/144/0/192 mixed
compute-3-05 (null) 128/64/0/192 mixed
compute-3-06 (null) 104/88/0/192 mixed
compute-3-07 (null) 24/168/0/192 mixed
compute-3-08 (null) 168/24/0/192 mixed
compute-4-01 (null) 120/8/0/128 mixed
compute-4-02 (null) 112/16/0/128 mixed
compute-4-03 (null) 112/16/0/128 mixed
compute-4-05 (null) 113/15/0/128 mixed
compute-4-06 (null) 97/31/0/128 mixed
compute-4-07 (null) 114/14/0/128 mixed
compute-4-08 (null) 116/12/0/128 mixed
gpu-3-01 gpu:V100:10(S:0-1),gpumem:no_consume:32G 0/0/80/80 drained
gpu-4-11 gpu:A100:4,gpumem:no_consume:80G 18/46/0/64 mixed-
gpu-4-12 gpu:A100:4,gpumem:no_consume:80G 36/28/0/64 mixed-
gpu-4-14 gpu:A100:4,gpumem:no_consume:80G 32/32/0/64 mixed-
gpu-4-15 gpu:A100:4,gpumem:no_consume:80G 32/32/0/64 mixed-
gpu-5-11 gpu:H100:4(S:0-1),gpumem:no_consume:80G 16/112/0/128 mixed-
gpu-5-21 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 18/78/0/96 mixed-
gpu-5-22 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 24/72/0/96 mixed-
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 18/78/0/96 mixed-
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 18/78/0/96 mixed-
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 14/82/0/96 mixed-
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 30/66/0/96 mixed-
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 14/82/0/96 mixed-
gpu-5-28 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 40/56/0/96 mixed-
gpu-5-31 gpu:H200:8(S:0-1),gpumem:no_consume:141G 20/108/0/128 mixed-
gpu-5-32 gpu:H200:8(S:0-1),gpumem:no_consume:141G 44/84/0/128 mixed-
gpu-5-41 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 22/74/0/96 mixed-
gpu-5-42 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 14/82/0/96 mixed-
gpu-5-43 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 84/12/0/96 mixed-
gpu-5-44 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 22/74/0/96 mixed-
gpu-6-01 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 14/82/0/96 mixed-
gpu-6-02 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-03 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 48/48/0/96 mixed-
gpu-6-04 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed-
gpu-6-05 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed-
gpu-6-06 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 4/92/0/96 mixed
gpu-6-07 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 36/60/0/96 mixed-
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 22/74/0/96 mixed-
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed-
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 48/48/0/96 mixed-
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed-
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 14/82/0/96 mixed-
gpu-6-14 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 22/74/0/96 mixed-
gpu-6-15 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 4/0/92/96 draining
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed-
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 48/48/0/96 mixed-
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 0/96/0/96 reserved
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 0/112/0/112 reserved
```

## sacct 2653242,2656396,2653234,2653240,2653238,2653228

```
$ sacct -P -j 2653242,2656396,2653234,2653240,2653238,2653228 --format=JobID,JobName%30,Partition,State,ExitCode,Submit,Start,End,Elapsed,MaxRSS,ReqMem,AllocTRES%60,NodeList
JobID|JobName|Partition|State|ExitCode|Submit|Start|End|Elapsed|MaxRSS|ReqMem|AllocTRES|NodeList
2653228|q_dm_sep2023_d1q_solve|short|COMPLETED|0:0|2026-12-04T06:31:20|2026-12-04T06:33:12|2026-12-04T06:46:22|00:13:10||160G|billing=8,cpu=8,gres/gpu=1,mem=160G,node=1|gpu-4-11
2653228.batch|batch||COMPLETED|0:0|2026-12-04T06:33:12|2026-12-04T06:33:12|2026-12-04T06:46:22|00:13:10|68399020K||cpu=8,gres/gpu=1,mem=160G,node=1|gpu-4-11
2653234|q_dm_aug2023b_d1q_solve|short|COMPLETED|0:0|2026-12-04T06:31:20|2026-12-04T06:43:20|2026-12-04T06:50:06|00:06:46||160G|billing=8,cpu=8,gres/gpu=1,mem=160G,node=1|gpu-5-31
2653234.batch|batch||COMPLETED|0:0|2026-12-04T06:43:20|2026-12-04T06:43:20|2026-12-04T06:50:06|00:06:46|38579832K||cpu=8,gres/gpu=1,mem=160G,node=1|gpu-5-31
2653238|q_dm_jul2021_d1q_solve|short|COMPLETED|0:0|2026-12-04T06:31:20|2026-12-04T06:48:54|2026-12-04T06:56:43|00:07:49||160G|billing=8,cpu=8,gres/gpu=1,mem=160G,node=1|gpu-4-15
2653238.batch|batch||COMPLETED|0:0|2026-12-04T06:48:54|2026-12-04T06:48:54|2026-12-04T06:56:43|00:07:49|38316844K||cpu=8,gres/gpu=1,mem=160G,node=1|gpu-4-15
2653240|q_dm_jul2023_d1q_solve|short|COMPLETED|0:0|2026-12-04T06:31:20|2026-12-04T06:49:55|2026-12-04T06:56:43|00:06:48||160G|billing=8,cpu=8,gres/gpu=1,mem=160G,node=1|gpu-5-31
2653240.batch|batch||COMPLETED|0:0|2026-12-04T06:49:55|2026-12-04T06:49:55|2026-12-04T06:56:43|00:06:48|38242572K||cpu=8,gres/gpu=1,mem=160G,node=1|gpu-5-31
2653242|q_dm_sep2021_d1q_solve|short|COMPLETED|0:0|2026-12-04T06:31:20|2026-12-04T06:50:25|2026-12-04T06:59:39|00:09:14||160G|billing=8,cpu=8,gres/gpu=1,mem=160G,node=1|gpu-5-31
2653242.batch|batch||COMPLETED|0:0|2026-12-04T06:50:25|2026-12-04T06:50:25|2026-12-04T06:59:39|00:09:14|48300800K||cpu=8,gres/gpu=1,mem=160G,node=1|gpu-5-31
2656396|q_dm_sep2021_rep2_solve|short|COMPLETED|0:0|2026-12-04T08:32:58|2026-12-04T10:21:53|2026-12-04T10:31:57|00:10:04||160G|billing=8,cpu=8,gres/gpu=1,mem=160G,node=1|gpu-4-12
2656396.batch|batch||COMPLETED|0:0|2026-12-04T10:21:53|2026-12-04T10:21:53|2026-12-04T10:31:57|00:10:04|48935484K||cpu=8,gres/gpu=1,mem=160G,node=1|gpu-4-12
```
