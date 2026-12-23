# Turing diagnostics: lat1_diag_2218

2026-12-23T00:59:50Z on compute-2-02.int.turing.wpi.edu, job 2815196, repo 28db2f5f32

## disk and quota

```
$ df -h /home/mgeldokla /home/mgeldokla/scratch /home/mgeldokla/scratch/lisflood
Filesystem                                                                                                                                                        Size  Used Avail Use% Mounted on
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/home/1c0b431a-0173-438f-85b5-1dfe3ac805cc     1.8P  1.2P  610T  67% /home
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  610T  67% /scratch
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  610T  67% /scratch
$ readlink -f /home/mgeldokla/scratch
/scratch/mgeldokla
$ quota -s
timeout: failed to run command ‘quota’: Permission denied
$ bash -c du -sh /home/mgeldokla/scratch/lisflood/* 2>/dev/null | sort -h | tail -n 50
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
26G	/home/mgeldokla/scratch/lisflood/design_v2
26G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_a_m1106z
26G	/home/mgeldokla/scratch/lisflood/vol1s2_v1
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
11T	/home/mgeldokla/scratch/lisflood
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
short* up 1-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
short* up 1-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
short* up 1-00:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
short* up 1-00:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
short* up 1-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
short* up 1-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
short* up 1-00:00:00 30 (null) 64+ 512000+
short* up 1-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
long up 7-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
long up 7-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
long up 7-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
long up 7-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
long up 7-00:00:00 30 (null) 64+ 512000+
long up 7-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
quick up 12:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
quick up 12:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
quick up 12:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
quick up 12:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
quick up 12:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
quick up 12:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
quick up 12:00:00 30 (null) 64+ 512000+
quick up 12:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
research up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
research up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
research up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
research up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
research up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
research up infinite 24 (null) 64+ 512000+
scavenger up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
scavenger up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
scavenger up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
scavenger up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
scavenger up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
scavenger up infinite 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
scavenger up infinite 31 (null) 64+ 512000+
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
2814519 mfw_guard short PENDING 0:00 15:00 (BeginTime) N/A
2815195 flood_queue short PENDING 0:00 45:00 (BeginTime) N/A
2815196 q_lat1_diag_2218 short RUNNING 1:21 30:00 compute-2-02 N/A
array tasks expanded: 3, job records: 3
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2814519 short     mgeldokl      57866          0        168      56694          5       1000
        2815195 short     mgeldokl      57705          0          7      56694          5       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G reserved
      4 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G mixed-
      7 aswin-02 EPYC-7543 (null) reserved
      4 compute-2-01 EPYC-7543,AMD (null) allocated
      1 compute-2-07 EPYC-7543,AMD (null) mixed-
      3 compute-2-02 EPYC-7543,AMD (null) mixed@
      1 compute-3-01 EPYC-9654,AMD (null) allocated@
      7 compute-3-02 EPYC-9654,AMD (null) mixed@
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G mixed-
      2 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G mixed-
      1 compute-4-03 Intel,6767P (null) allocated
      3 compute-4-02 Intel,6767P (null) mixed-
      3 compute-4-01 Intel,6767P (null) mixed@
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G down*
      2 gpu-5-23 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G allocated
      1 gpu-5-43 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G down*
      1 gpu-5-25 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G drained
      6 gpu-5-22 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed-
      2 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed@
      1 gpu-6-17 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G drained
     16 gpu-6-01 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed-
      3 gpu-6-02 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed@
      1 $ sinfo -N -p short -o %N %f %G %T --noheader
$ squeue -p short -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2589697 zhuang5 158956 N/A Dependency
2782318 egsmith 101817 gres/gpu:1 Dependency
2782317 egsmith 101817 gres/gpu:1 Dependency
2782316 egsmith 101817 gres/gpu:1 Dependency
2782315 egsmith 101817 gres/gpu:1 Dependency
2782306 egsmith 101817 gres/gpu:1 Dependency
2782305 egsmith 101817 gres/gpu:1 Dependency
2782304 egsmith 101817 gres/gpu:1 Dependency
2782303 egsmith 101817 gres/gpu:1 Dependency
2792126_[0-7,9-11] rvwani 95039 gres/gpu:4 Resources,Priority
2814385_4 kkumar4 79332 N/A Priority
2813390 asandhu 74290 gres/gpu:1 BeginTime
2808604 yzhao19 68409 N/A Dependency
2815087 klin5 64466 gres/gpu:1,gres/gpumem:80G Priority
2812940_8 yzhao19 63519 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G JobArrayTaskLimit
2812940_9 yzhao19 63519 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G JobArrayTaskLimit
2812940_7 yzhao19 63519 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G JobArrayTaskLimit
2813516_[0-35%5] yzhao19 62540 gres/gpu:H200:1 Priority
2781810 zbsavill 59870 N/A Dependency
2814519 mgeldokla 57866 N/A BeginTime
2815195 mgeldokla 57705 N/A BeginTime
2808526 rsaadatifard 53785 gres/gpu:4 QOSMaxGRESPerUser
2808528 rsaadatifard 53785 gres/gpu:4 QOSMaxGRESPerUser
2808530 rsaadatifard 53785 gres/gpu:4 QOSMaxGRESPerUser
2808532 rsaadatifard 53785 gres/gpu:4 QOSMaxGRESPerUser
2808534 rsaadatifard 53785 gres/gpu:4 QOSMaxGRESPerUser
2808536 rsaadatifard 53785 gres/gpu:4 QOSMaxGRESPerUser
2808538 rsaadatifard 53785 gres/gpu:4 QOSMaxGRESPerUser
2808540 rsaadatifard 53785 gres/gpu:4 QOSMaxGRESPerUser
2808542 rsaadatifard 53785 gres/gpu:4 QOSMaxGRESPerUser
2808544 rsaadatifard 53785 gres/gpu:4 QOSMaxGRESPerUser
2808546 rsaadatifard 53785 gres/gpu:4 QOSMaxGRESPerUser
2808548 rsaadatifard 53785 gres/gpu:4 QOSMaxGRESPerUser
2808549 rsaadatifard 53784 N/A Dependency
2808547 rsaadatifard 53784 N/A Dependency
2808545 rsaadatifard 53784 N/A Dependency
2808543 rsaadatifard 53784 N/A Dependency
2808541 rsaadatifard 53784 N/A Dependency
2808539 rsaadatifard 53784 N/A Dependency
2808537 rsaadatifard 53784 N/A Dependency
2808535 rsaadatifard 53784 N/A Dependency
2808533 rsaadatifard 53784 N/A Dependency
2808531 rsaadatifard 53784 N/A Dependency
2808529 rsaadatifard 53784 N/A Dependency
2808527 rsaadatifard 53784 N/A Dependency
2808525 rsaadatifard 53784 N/A Dependency
2808523 rsaadatifard 53784 N/A Dependency
2808521 rsaadatifard 53784 N/A Dependency
2807383 egsmith 53391 gres/gpu:1 Dependency
2807382 egsmith 53391 gres/gpu:1 Dependency
2809117_[8] mttimko 50526 N/A Priority
2809118_[1] mttimko 50526 N/A Priority
2809119_[15] mttimko 50526 N/A Priority
2812914 ajamali 48772 gres/gpu:H200:1 Priority
2813779 ajamali 47036 gres/gpu:H200:1 Priority
2814388 ajamali 45942 gres/gpu:H200:1 Priority
2814330 bmgrande 45383 gres/gpu:2 Priority
2799018 kle6 37247 gres/gpu:3 Priority
2799012 kle6 37247 gres/gpu:3 Priority
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2815110 mttimko 51763 N/A BeginTime
2814295 dsingh1 14566 N/A Dependency
2814389 dsingh1 14420 N/A Dependency
2814486 dsingh1 14189 gres/gpu:1 Dependency
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
     13 N/A compute-2-02
      8 N/A gpu-5-41
      8 N/A gpu-5-21
      7 N/A compute-2-08
      6 N/A gpu-5-22
      6 N/A compute-2-05
      5 N/A gpu-6-18
      5 N/A gpu-6-16
      5 N/A gpu-6-04
      5 N/A gpu-6-03
      5 N/A gpu-5-42
      5 N/A compute-3-01
      5 N/A compute-2-07
      4 gres/gpu:1 gpu-5-23
      4 N/A gpu-6-07
      4 N/A gpu-6-02
      4 N/A gpu-6-01
      4 N/A gpu-5-28
      3 gres/gpu:1 gpu-5-44
      3 gres/gpu:1 gpu-5-28
      3 gres/gpu:1 gpu-5-27
      3 gres/gpu:1 gpu-4-12
      3 N/A gpu-6-08
      3 N/A gpu-6-06
      3 N/A gpu-5-31
      3 N/A gpu-5-24
      3 N/A compute-4-01
      2 gres/gpu:4 gpu-5-31
      2 gres/gpu:1 gpu-6-20
      2 gres/gpu:1 gpu-6-18
$ sinfo -p short -N -o %N %G %C %T --noheader
aswin-02 (null) 0/64/0/64 reserved
aswin-03 (null) 0/64/0/64 reserved
aswin-04 (null) 0/64/0/64 reserved
aswin-05 (null) 0/64/0/64 reserved
aswin-06 (null) 0/64/0/64 reserved
aswin-07 (null) 0/64/0/64 reserved
aswin-08 (null) 0/64/0/64 reserved
compute-2-01 (null) 64/0/0/64 allocated
compute-2-02 (null) 63/1/0/64 mixed@
compute-2-03 (null) 64/0/0/64 allocated
compute-2-04 (null) 62/2/0/64 mixed@
compute-2-05 (null) 64/0/0/64 allocated
compute-2-06 (null) 24/40/0/64 mixed@
compute-2-07 (null) 60/4/0/64 mixed-
compute-2-08 (null) 64/0/0/64 allocated
compute-3-01 (null) 192/0/0/192 allocated@
compute-3-02 (null) 179/13/0/192 mixed@
compute-3-03 (null) 181/11/0/192 mixed@
compute-3-04 (null) 139/53/0/192 mixed@
compute-3-05 (null) 131/61/0/192 mixed@
compute-3-06 (null) 131/61/0/192 mixed@
compute-3-07 (null) 131/61/0/192 mixed@
compute-3-08 (null) 131/61/0/192 mixed@
compute-4-01 (null) 97/31/0/128 mixed@
compute-4-02 (null) 124/4/0/128 mixed-
compute-4-03 (null) 128/0/0/128 allocated
compute-4-05 (null) 5/123/0/128 mixed@
compute-4-06 (null) 97/31/0/128 mixed@
compute-4-07 (null) 8/120/0/128 mixed-
compute-4-08 (null) 68/60/0/128 mixed-
gpu-4-11 gpu:A100:4,gpumem:no_consume:80G 14/50/0/64 mixed-
gpu-4-12 gpu:A100:4,gpumem:no_consume:80G 18/46/0/64 mixed-
gpu-4-14 gpu:A100:4,gpumem:no_consume:80G 58/6/0/64 mixed-
gpu-4-15 gpu:A100:4,gpumem:no_consume:80G 32/32/0/64 mixed-
gpu-5-11 gpu:H100:4(S:0-1),gpumem:no_consume:80G 60/68/0/128 mixed-
gpu-5-21 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 78/18/0/96 mixed@
gpu-5-22 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 58/38/0/96 mixed-
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96/0/0/96 allocated
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 60/36/0/96 mixed@
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 drained
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 52/44/0/96 mixed-
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 68/28/0/96 mixed-
gpu-5-28 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 88/8/0/96 mixed-
gpu-5-31 gpu:H200:8(S:0-1),gpumem:no_consume:141G 112/16/0/128 mixed-
gpu-5-32 gpu:H200:8(S:0-1),gpumem:no_consume:141G 32/96/0/128 mixed-
gpu-5-41 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 68/28/0/96 mixed-
gpu-5-42 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 60/36/0/96 mixed-
gpu-5-43 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 down*
gpu-5-44 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96/0/0/96 allocated
gpu-6-01 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 44/52/0/96 mixed-
gpu-6-02 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 48/48/0/96 mixed@
gpu-6-03 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 52/44/0/96 mixed-
gpu-6-04 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 46/50/0/96 mixed@
gpu-6-05 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 40/56/0/96 mixed-
gpu-6-06 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 40/56/0/96 mixed-
gpu-6-07 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 90/6/0/96 mixed-
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 88/8/0/96 mixed-
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 80/16/0/96 mixed-
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 76/20/0/96 mixed-
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 18/78/0/96 mixed-
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed-
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed@
gpu-6-14 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed-
gpu-6-15 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 76/20/0/96 mixed-
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 64/32/0/96 mixed-
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 drained
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 52/44/0/96 mixed-
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed-
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 56/40/0/96 mixed-
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 0/0/96/96 down*
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 0/112/0/112 reserved
```

## sacct 2813817,2813818

```
$ sacct -P -j 2813817,2813818 --format=JobID,JobName%30,Partition,State,ExitCode,Submit,Start,End,Elapsed,MaxRSS,ReqMem,AllocTRES%60,NodeList
JobID|JobName|Partition|State|ExitCode|Submit|Start|End|Elapsed|MaxRSS|ReqMem|AllocTRES|NodeList
2813817_0|q_fcd3_forecast_d3_2026122218|short|COMPLETED|0:0|2026-12-22T19:51:38|2026-12-22T19:51:57|2026-12-22T20:36:31|00:44:34||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2813817_0.batch|batch||COMPLETED|0:0|2026-12-22T19:51:57|2026-12-22T19:51:57|2026-12-22T20:36:31|00:44:34|94839932K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2813817_1|q_fcd3_forecast_d3_2026122218|short|COMPLETED|0:0|2026-12-22T19:51:38|2026-12-22T19:51:57|2026-12-22T20:36:29|00:44:32||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2813817_1.batch|batch||COMPLETED|0:0|2026-12-22T19:51:57|2026-12-22T19:51:57|2026-12-22T20:36:29|00:44:32|93333396K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2813817_2|q_fcd3_forecast_d3_2026122218|short|COMPLETED|0:0|2026-12-22T19:51:38|2026-12-22T19:54:29|2026-12-22T20:44:59|00:50:30||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-4-15
2813817_2.batch|batch||COMPLETED|0:0|2026-12-22T19:54:29|2026-12-22T19:54:29|2026-12-22T20:44:59|00:50:30|83110808K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-4-15
2813817_3|q_fcd3_forecast_d3_2026122218|short|COMPLETED|0:0|2026-12-22T19:51:38|2026-12-22T20:51:13|2026-12-22T21:35:28|00:44:15||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2813817_3.batch|batch||COMPLETED|0:0|2026-12-22T20:51:13|2026-12-22T20:51:13|2026-12-22T21:35:28|00:44:15|86757484K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2813817_4|q_fcd3_forecast_d3_2026122218|short|COMPLETED|0:0|2026-12-22T19:51:38|2026-12-22T20:51:44|2026-12-22T21:35:34|00:43:50||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2813817_4.batch|batch||COMPLETED|0:0|2026-12-22T20:51:44|2026-12-22T20:51:44|2026-12-22T21:35:34|00:43:50|86420896K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2813817_5|q_fcd3_forecast_d3_2026122218|short|COMPLETED|0:0|2026-12-22T19:51:38|2026-12-22T20:52:14|2026-12-22T21:42:55|00:50:41||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-4-15
2813817_5.batch|batch||COMPLETED|0:0|2026-12-22T20:52:14|2026-12-22T20:52:14|2026-12-22T21:42:55|00:50:41|100661376K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-4-15
2813817_6|q_fcd3_forecast_d3_2026122218|short|COMPLETED|0:0|2026-12-22T19:51:38|2026-12-22T20:52:45|2026-12-22T21:36:58|00:44:13||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2813817_6.batch|batch||COMPLETED|0:0|2026-12-22T20:52:45|2026-12-22T20:52:45|2026-12-22T21:36:58|00:44:13|93481444K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2813817_7|q_fcd3_forecast_d3_2026122218|short|COMPLETED|0:0|2026-12-22T19:51:38|2026-12-22T20:54:46|2026-12-22T21:49:09|00:54:23||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-4-14
2813817_7.batch|batch||COMPLETED|0:0|2026-12-22T20:54:46|2026-12-22T20:54:46|2026-12-22T21:49:09|00:54:23|100661484K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-4-14
2813818_0|q_fcd3_forecast_d3_2026122218_post|short|COMPLETED|0:0|2026-12-22T19:51:38|2026-12-22T23:08:54|2026-12-22T23:38:06|00:29:12||112G|billing=8,cpu=8,mem=112G,node=1|gpu-6-19
2813818_0.batch|batch||COMPLETED|0:0|2026-12-22T23:08:54|2026-12-22T23:08:54|2026-12-22T23:38:06|00:29:12|59756584K||cpu=8,mem=112G,node=1|gpu-6-19
2813818_1|q_fcd3_forecast_d3_2026122218_post|short|COMPLETED|0:0|2026-12-22T19:51:38|2026-12-22T21:12:04|2026-12-22T21:37:07|00:25:03||112G|billing=8,cpu=8,mem=112G,node=1|gpu-5-44
2813818_1.batch|batch||COMPLETED|0:0|2026-12-22T21:12:04|2026-12-22T21:12:04|2026-12-22T21:37:07|00:25:03|60339540K||cpu=8,mem=112G,node=1|gpu-5-44
2813818_2|q_fcd3_forecast_d3_2026122218_post|short|COMPLETED|0:0|2026-12-22T19:51:38|2026-12-22T21:12:04|2026-12-22T21:36:33|00:24:29||112G|billing=8,cpu=8,mem=112G,node=1|gpu-5-28
2813818_2.batch|batch||COMPLETED|0:0|2026-12-22T21:12:04|2026-12-22T21:12:04|2026-12-22T21:36:33|00:24:29|60336168K||cpu=8,mem=112G,node=1|gpu-5-28
2813818_3|q_fcd3_forecast_d3_2026122218_post|short|COMPLETED|0:0|2026-12-22T19:51:38|2026-12-22T23:08:54|2026-12-22T23:30:14|00:21:20||112G|billing=8,cpu=8,mem=112G,node=1|gpu-6-19
2813818_3.batch|batch||COMPLETED|0:0|2026-12-22T23:08:54|2026-12-22T23:08:54|2026-12-22T23:30:14|00:21:20|57059268K||cpu=8,mem=112G,node=1|gpu-6-19
2813818_4|q_fcd3_forecast_d3_2026122218_post|short|COMPLETED|0:0|2026-12-22T19:51:38|2026-12-22T23:08:54|2026-12-22T23:29:54|00:21:00||112G|billing=8,cpu=8,mem=112G,node=1|gpu-6-19
2813818_4.batch|batch||COMPLETED|0:0|2026-12-22T23:08:54|2026-12-22T23:08:54|2026-12-22T23:29:54|00:21:00|55118396K||cpu=8,mem=112G,node=1|gpu-6-19
2813818_5|q_fcd3_forecast_d3_2026122218_post|short|COMPLETED|0:0|2026-12-22T19:51:38|2026-12-22T23:08:54|2026-12-22T23:29:20|00:20:26||112G|billing=8,cpu=8,mem=112G,node=1|gpu-6-07
2813818_5.batch|batch||COMPLETED|0:0|2026-12-22T23:08:54|2026-12-22T23:08:54|2026-12-22T23:29:20|00:20:26|55609244K||cpu=8,mem=112G,node=1|gpu-6-07
2813818_6|q_fcd3_forecast_d3_2026122218_post|short|COMPLETED|0:0|2026-12-22T19:51:38|2026-12-22T23:08:54|2026-12-22T23:52:55|00:44:01||112G|billing=8,cpu=8,mem=112G,node=1|gpu-6-05
2813818_6.batch|batch||COMPLETED|0:0|2026-12-22T23:08:54|2026-12-22T23:08:54|2026-12-22T23:52:55|00:44:01|55154684K||cpu=8,mem=112G,node=1|gpu-6-05
2813818_7|q_fcd3_forecast_d3_2026122218_post|short|COMPLETED|0:0|2026-12-22T19:51:38|2026-12-22T23:08:54|2026-12-22T23:45:38|00:36:44||112G|billing=8,cpu=8,mem=112G,node=1|gpu-6-05
2813818_7.batch|batch||COMPLETED|0:0|2026-12-22T23:08:54|2026-12-22T23:08:54|2026-12-22T23:45:38|00:36:44|55204928K||cpu=8,mem=112G,node=1|gpu-6-05
```

## tail $LF_WORK/fcd3_forecast_d3_2026122218/m0/times

```
$ tail -n 60 /home/mgeldokla/scratch/lisflood/fcd3_forecast_d3_2026122218/m0/times
start=2026-12-22T19:52:02Z
member=2026-12-22T18Z
git=d1461a0d73
settings=LF_BASEFLOW_WATER=0 LF_CN_SCALE=0.88 LF_INFIL_MMH=2 LF_LOSS=cn LF_PHASE=1 LF_SPINUP_H=12
solved=2026-12-22T20:36:31Z
post_start=2026-12-22T23:09:10Z
post_w9=2026-12-22T23:25:29Z
finish=2026-12-22T23:30:47Z
```

## tail $LF_WORK/fcd3_forecast_d3_2026122218/m1/times

```
$ tail -n 60 /home/mgeldokla/scratch/lisflood/fcd3_forecast_d3_2026122218/m1/times
start=2026-12-22T19:52:02Z
member=2026-12-22T12Z
git=d1461a0d73
settings=LF_BASEFLOW_WATER=0 LF_CN_SCALE=0.88 LF_INFIL_MMH=2 LF_LOSS=cn LF_PHASE=1 LF_SPINUP_H=12
solved=2026-12-22T20:36:29Z
post_start=2026-12-22T21:12:13Z
post_w9=2026-12-22T21:31:10Z
finish=2026-12-22T21:37:07Z
```
