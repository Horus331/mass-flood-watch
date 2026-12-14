# Turing diagnostics: cv1b_diag4

2026-12-14T18:57:14Z on compute-2-06.int.turing.wpi.edu, job 2781651, repo 92464ff119

## disk and quota

```
$ df -h /home/mgeldokla /home/mgeldokla/scratch /home/mgeldokla/scratch/lisflood
Filesystem                                                                                                                                                        Size  Used Avail Use% Mounted on
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/home/1c0b431a-0173-438f-85b5-1dfe3ac805cc     1.8P  1.2P  590T  68% /home
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  590T  68% /scratch
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  590T  68% /scratch
$ readlink -f /home/mgeldokla/scratch
/scratch/mgeldokla
$ quota -s
timeout: failed to run command ‘quota’: Permission denied
$ bash -c du -sh /home/mgeldokla/scratch/lisflood/* 2>/dev/null | sort -h | tail -n 50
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
8.8T	/home/mgeldokla/scratch/lisflood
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
short* up 1-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
short* up 1-00:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
short* up 1-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
short* up 1-00:00:00 30 (null) 64+ 512000+
short* up 1-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
short* up 1-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
short* up 1-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
long up 7-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
long up 7-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
long up 7-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
long up 7-00:00:00 30 (null) 64+ 512000+
long up 7-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
long up 7-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
long up 7-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
quick up 12:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
quick up 12:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
quick up 12:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
quick up 12:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
quick up 12:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
quick up 12:00:00 30 (null) 64+ 512000+
quick up 12:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
quick up 12:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
quick up 12:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
research up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
research up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
research up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
research up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
research up infinite 24 (null) 64+ 512000+
research up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
research up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
scavenger up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
scavenger up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
scavenger up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
scavenger up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
scavenger up infinite 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
scavenger up infinite 31 (null) 64+ 512000+
scavenger up infinite 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
scavenger up infinite 8 gpu:A30:4(S:0-1),gpumem:no_consume:24G 96 244140
scavenger up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
scavenger up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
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
2781652_[112-124%12] q_loso1c_r5 long PENDING 0:00 8:00:00 (JobArrayTaskLimit) N/A
2781654_[150-174%12] q_loso1c_r7 long PENDING 0:00 8:00:00 (Dependency) N/A
2781653_[125-149%12] q_loso1c_r6 long PENDING 0:00 8:00:00 (Dependency) N/A
2781652_100 q_loso1c_r5 long RUNNING 0:29 8:00:00 compute-2-08 N/A
2781652_101 q_loso1c_r5 long RUNNING 0:29 8:00:00 compute-2-01 N/A
2781652_102 q_loso1c_r5 long RUNNING 0:29 8:00:00 compute-2-04 N/A
2781652_103 q_loso1c_r5 long RUNNING 0:29 8:00:00 compute-2-04 N/A
2781652_104 q_loso1c_r5 long RUNNING 0:29 8:00:00 compute-2-02 N/A
2781652_105 q_loso1c_r5 long RUNNING 0:29 8:00:00 compute-2-02 N/A
2781652_106 q_loso1c_r5 long RUNNING 0:29 8:00:00 compute-2-03 N/A
2781652_107 q_loso1c_r5 long RUNNING 0:29 8:00:00 compute-2-03 N/A
2781652_108 q_loso1c_r5 long RUNNING 0:29 8:00:00 compute-3-01 N/A
2781652_109 q_loso1c_r5 long RUNNING 0:29 8:00:00 compute-3-03 N/A
2781652_110 q_loso1c_r5 long RUNNING 0:29 8:00:00 compute-3-03 N/A
2781652_111 q_loso1c_r5 long RUNNING 0:29 8:00:00 compute-4-08 N/A
2781650 flood_queue short PENDING 0:00 20:00 (BeginTime) N/A
2781651 q_cv1b_diag4 short RUNNING 0:29 30:00 compute-2-06 N/A
array tasks expanded: 77, job records: 17
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2781650 short     mgeldokl      60481          0          0      59477          5       1000
        2781652 long      mgeldokl      59582          0          0      59477          6        100
        2781653 long      mgeldokl      59582          0          0      59477          6        100
        2781654 long      mgeldokl      59582          0          0      59477          6        100
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G mixed
      1 gpu-4-15 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G allocated
      1 gpu-4-14 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G drained
      2 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G mixed-
      7 aswin-02 EPYC-7543 (null) reserved
      4 compute-2-04 EPYC-7543,AMD (null) allocated
      4 compute-2-01 EPYC-7543,AMD (null) mixed
      3 compute-3-06 EPYC-9654,AMD (null) allocated
      5 compute-3-01 EPYC-9654,AMD (null) mixed
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G mixed-
      2 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G draining
      2 compute-4-03 Intel,6767P (null) allocated
      5 compute-4-01 Intel,6767P (null) mixed
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G reserved
      4 gpu-5-41 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G draining
      7 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed
      1 gpu-5-23 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed-
      1 gpu-6-06 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G allocated
      1 gpu-6-17 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G drained
      7 gpu-6-02 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G idle
     11 gpu-6-01 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed
      1 gpu-3-01 V100 gpu:V100:10(S:0-1),gpumem:no_consume:32G drained*
      1 $ sinfo -N -p short -o %N %f %G %T --noheader
$ squeue -p short -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2589697 zhuang5 158947 N/A Dependency
2735815_5 egsmith 78991 gres/gpu:1 Dependency
2735815_4 egsmith 78991 gres/gpu:1 Dependency
2735815_3 egsmith 78991 gres/gpu:1 Dependency
2735815_2 egsmith 78991 gres/gpu:1 Dependency
2735815_1 egsmith 78991 gres/gpu:1 Dependency
2735815_0 egsmith 78991 gres/gpu:1 Dependency
2735814_[0-5%2] egsmith 78991 gres/gpu:1 Dependency
2781339 spande 70646 N/A Priority
2774269_[0-5%6] egsmith 65043 gres/gpu:1 Dependency
2774268_[0-5%6] egsmith 65043 gres/gpu:1 Dependency
2781316 wzhao8 64368 N/A Dependency
2781568 wzhao8 64119 N/A Dependency
2778062_[17-21%8] mttimko 62980 N/A JobArrayTaskLimit
2781439 mataeikachooei 62218 gres/gpu:1 Priority
2781438 mataeikachooei 62218 gres/gpu:1 Priority
2781437 mataeikachooei 62218 gres/gpu:1 Priority
2781436 mataeikachooei 62218 gres/gpu:1 Priority
2781435 mataeikachooei 62218 gres/gpu:1 Priority
2781471 mataeikachooei 62218 gres/gpu:1 Priority
2781470 mataeikachooei 62218 gres/gpu:1 Priority
2781469 mataeikachooei 62218 gres/gpu:1 Priority
2781468 mataeikachooei 62218 gres/gpu:1 Priority
2781467 mataeikachooei 62218 gres/gpu:1 Priority
2781466 mataeikachooei 62218 gres/gpu:1 Priority
2781465 mataeikachooei 62218 gres/gpu:1 Priority
2781464 mataeikachooei 62218 gres/gpu:1 Priority
2781463 mataeikachooei 62218 gres/gpu:1 Priority
2781462 mataeikachooei 62218 gres/gpu:1 Priority
2781461 mataeikachooei 62218 gres/gpu:1 Priority
2781460 mataeikachooei 62218 gres/gpu:1 Priority
2781459 mataeikachooei 62218 gres/gpu:1 Priority
2781458 mataeikachooei 62218 gres/gpu:1 Priority
2781457 mataeikachooei 62218 gres/gpu:1 Priority
2781456 mataeikachooei 62218 gres/gpu:1 Priority
2781455 mataeikachooei 62218 gres/gpu:1 Priority
2781454 mataeikachooei 62218 gres/gpu:1 Priority
2781453 mataeikachooei 62218 gres/gpu:1 Priority
2781452 mataeikachooei 62218 gres/gpu:1 Priority
2781451 mataeikachooei 62218 gres/gpu:1 Priority
2781450 mataeikachooei 62218 gres/gpu:1 Priority
2781449 mataeikachooei 62218 gres/gpu:1 Priority
2781448 mataeikachooei 62218 gres/gpu:1 Priority
2781447 mataeikachooei 62218 gres/gpu:1 Priority
2781446 mataeikachooei 62218 gres/gpu:1 Priority
2781445 mataeikachooei 62218 gres/gpu:1 Priority
2781444 mataeikachooei 62218 gres/gpu:1 Priority
2781443 mataeikachooei 62218 gres/gpu:1 Priority
2781442 mataeikachooei 62218 gres/gpu:1 Priority
2781441 mataeikachooei 62218 gres/gpu:1 Priority
2781440 mataeikachooei 62218 gres/gpu:1 Priority
2781427 mataeikachooei 62217 gres/gpu:1 Priority
2781426 mataeikachooei 62217 gres/gpu:1 Priority
2781425 mataeikachooei 62217 gres/gpu:1 Priority
2781424 mataeikachooei 62217 gres/gpu:1 Priority
2781423 mataeikachooei 62217 gres/gpu:1 Priority
2781422 mataeikachooei 62217 gres/gpu:1 Priority
2781421 mataeikachooei 62217 gres/gpu:1 Priority
2781420 mataeikachooei 62217 gres/gpu:1 Priority
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2768836 mttimko 82528 N/A Dependency
2755315 egsmith 81057 gres/gpu:V100:1 ReqNodeNotAvail, UnavailableNodes:gpu-3-01
2780680 mttimko 60856 N/A BeginTime
2734654 qli7 47283 gres/gpu:H200:1 Nodes required for job are DOWN, DRAINED or reserved for jobs in higher priority partitions
2780307 dsingh1 17393 gres/gpu:1,gres/gpumem:24G Dependency
2780308 dsingh1 17369 gres/gpu:1,gres/gpumem:24G QOSMaxGRESPerUser
2780668 dsingh1 15707 gres/gpu:1,gres/gpumem:24G QOSMaxGRESPerUser
2781497 kle6 15672 N/A Dependency
2781626 dsingh1 5001 gres/gpu:1,gres/gpumem:24G QOSMaxGRESPerUser
2781633 dsingh1 4968 gres/gpu:1,gres/gpumem:16G QOSMaxGRESPerUser
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
     24 N/A compute-3-05
     13 N/A compute-3-06
     12 N/A gpu-5-21
      9 N/A gpu-6-18
      9 N/A compute-3-04
      8 N/A gpu-6-05
      8 N/A gpu-5-24
      8 N/A compute-3-07
      7 N/A gpu-6-20
      7 N/A gpu-6-19
      7 N/A gpu-5-28
      7 N/A compute-3-03
      6 N/A gpu-5-43
      6 N/A gpu-5-26
      6 N/A gpu-5-23
      6 N/A gpu-5-22
      6 N/A compute-2-08
      6 N/A compute-2-06
      5 N/A compute-4-02
      5 N/A compute-3-08
      5 N/A compute-2-04
      4 gres/gpu:H200:1 gpu-5-32
      4 gres/gpu:1 gpu-5-44
      4 N/A gpu-5-27
      4 N/A compute-3-02
      4 N/A compute-3-01
      4 N/A compute-2-07
      4 N/A compute-2-01
      3 gres/gpu:1 gpu-5-42
      3 gres/gpu:1 gpu-4-12
$ sinfo -p short -N -o %N %G %C %T --noheader
aswin-02 (null) 0/64/0/64 reserved
aswin-03 (null) 0/64/0/64 reserved
aswin-04 (null) 0/64/0/64 reserved
aswin-05 (null) 0/64/0/64 reserved
aswin-06 (null) 0/64/0/64 reserved
aswin-07 (null) 0/64/0/64 reserved
aswin-08 (null) 0/64/0/64 reserved
compute-2-01 (null) 56/8/0/64 mixed
compute-2-02 (null) 52/12/0/64 mixed
compute-2-03 (null) 52/12/0/64 mixed
compute-2-04 (null) 64/0/0/64 allocated
compute-2-05 (null) 64/0/0/64 allocated
compute-2-06 (null) 57/7/0/64 mixed
compute-2-07 (null) 64/0/0/64 allocated
compute-2-08 (null) 64/0/0/64 allocated
compute-3-01 (null) 177/15/0/192 mixed
compute-3-02 (null) 184/8/0/192 mixed
compute-3-03 (null) 184/8/0/192 mixed
compute-3-04 (null) 156/36/0/192 mixed
compute-3-05 (null) 189/3/0/192 mixed
compute-3-06 (null) 192/0/0/192 allocated
compute-3-07 (null) 192/0/0/192 allocated
compute-3-08 (null) 192/0/0/192 allocated
compute-4-01 (null) 48/80/0/128 mixed
compute-4-02 (null) 81/47/0/128 mixed
compute-4-03 (null) 128/0/0/128 allocated
compute-4-05 (null) 128/0/0/128 allocated
compute-4-06 (null) 112/16/0/128 mixed
compute-4-07 (null) 108/20/0/128 mixed
compute-4-08 (null) 41/87/0/128 mixed
gpu-3-01 gpu:V100:10(S:0-1),gpumem:no_consume:32G 0/0/80/80 drained*
gpu-4-11 gpu:A100:4,gpumem:no_consume:80G 28/36/0/64 mixed-
gpu-4-12 gpu:A100:4,gpumem:no_consume:80G 56/8/0/64 mixed-
gpu-4-14 gpu:A100:4,gpumem:no_consume:80G 0/0/64/64 drained
gpu-4-15 gpu:A100:4,gpumem:no_consume:80G 64/0/0/64 allocated
gpu-5-11 gpu:H100:4(S:0-1),gpumem:no_consume:80G 32/96/0/128 mixed-
gpu-5-21 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 66/30/0/96 mixed
gpu-5-22 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 62/34/0/96 mixed
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 58/38/0/96 mixed-
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 60/36/0/96 mixed
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 72/24/0/96 mixed
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 58/38/0/96 mixed
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 60/36/0/96 mixed
gpu-5-28 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 62/34/0/96 mixed
gpu-5-31 gpu:H200:8(S:0-1),gpumem:no_consume:141G 32/0/96/128 draining
gpu-5-32 gpu:H200:8(S:0-1),gpumem:no_consume:141G 48/0/80/128 draining
gpu-5-41 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 46/0/50/96 draining
gpu-5-42 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 68/0/28/96 draining
gpu-5-43 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 68/0/28/96 draining
gpu-5-44 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 50/0/46/96 draining
gpu-6-01 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 4/92/0/96 mixed
gpu-6-02 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/96/0/96 idle
gpu-6-03 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/96/0/96 idle
gpu-6-04 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 32/64/0/96 mixed
gpu-6-05 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 80/16/0/96 mixed
gpu-6-06 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96/0/0/96 allocated
gpu-6-07 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 24/72/0/96 mixed
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/96/0/96 idle
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/96/0/96 idle
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/96/0/96 idle
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-14 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/96/0/96 idle
gpu-6-15 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/96/0/96 idle
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 drained
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 68/28/0/96 mixed
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 58/38/0/96 mixed
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 60/36/0/96 mixed
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 0/96/0/96 reserved
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 52/60/0/112 mixed
```

## work folder culvert_v1/work_cv1_sep2018w_shrewsbury_20m_sized/run_sep2018w_proto_cv1_sep2018w_shrewsbury_20m_sized

```
$ du -sh /home/mgeldokla/scratch/lisflood/culvert_v1/work_cv1_sep2018w_shrewsbury_20m_sized/run_sep2018w_proto_cv1_sep2018w_shrewsbury_20m_sized
1.3G	/home/mgeldokla/scratch/lisflood/culvert_v1/work_cv1_sep2018w_shrewsbury_20m_sized/run_sep2018w_proto_cv1_sep2018w_shrewsbury_20m_sized
$ du -sh /home/mgeldokla/scratch/lisflood/culvert_v1/work_cv1_sep2018w_shrewsbury_20m_sized/run_sep2018w_proto_cv1_sep2018w_shrewsbury_20m_sized/results
1.2G	/home/mgeldokla/scratch/lisflood/culvert_v1/work_cv1_sep2018w_shrewsbury_20m_sized/run_sep2018w_proto_cv1_sep2018w_shrewsbury_20m_sized/results
wd: 30 files, last res-0029.wd 6001145 bytes
elev: 30 files, last res-0029.elev 9759770 bytes
Vx: 30 files, last res-0029.Vx 6060131 bytes
Vy: 30 files, last res-0029.Vy 6067304 bytes
Qx: 30 files, last res-0029.Qx 6039543 bytes
Qy: 30 files, last res-0029.Qy 6045692 bytes
-rw-rw-r-- 1 mgeldokla mgeldokla 6060316 Dec 13 12:57 res-0028.Vx
-rw-rw-r-- 1 mgeldokla mgeldokla 6067487 Dec 13 12:57 res-0028.Vy
-rw-rw-r-- 1 mgeldokla mgeldokla 9757466 Dec 13 12:57 res-0028.elev
-rw-rw-r-- 1 mgeldokla mgeldokla 6001145 Dec 13 12:57 res-0028.wd
-rw-rw-r-- 1 mgeldokla mgeldokla 6039543 Dec 13 12:59 res-0029.Qx
-rw-rw-r-- 1 mgeldokla mgeldokla 6045692 Dec 13 12:59 res-0029.Qy
-rw-rw-r-- 1 mgeldokla mgeldokla 6060131 Dec 13 12:59 res-0029.Vx
-rw-rw-r-- 1 mgeldokla mgeldokla 6067304 Dec 13 12:59 res-0029.Vy
-rw-rw-r-- 1 mgeldokla mgeldokla 9759770 Dec 13 12:59 res-0029.elev
-rw-rw-r-- 1 mgeldokla mgeldokla 6001145 Dec 13 12:59 res-0029.wd
-rw-rw-r-- 1 mgeldokla mgeldokla 7700034 Dec 13 12:13 res.dem
-rw-rw-r-- 1 mgeldokla mgeldokla   26921 Dec 13 13:01 res.mass
```
