# Turing diagnostics: diag_m1bi_rain

2026-12-09T07:09:09Z on compute-2-08.int.turing.wpi.edu, job 2730034, repo cb5f6b3827

## disk and quota

```
$ df -h /home/mgeldokla /home/mgeldokla/scratch /home/mgeldokla/scratch/lisflood
Filesystem                                                                                                                                                        Size  Used Avail Use% Mounted on
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/home/1c0b431a-0173-438f-85b5-1dfe3ac805cc     1.8P  1.2P  620T  66% /home
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  620T  66% /scratch
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  620T  66% /scratch
$ readlink -f /home/mgeldokla/scratch
/scratch/mgeldokla
$ quota -s
timeout: failed to run command 'quota': Permission denied
$ bash -c du -sh /home/mgeldokla/scratch/lisflood/* 2>/dev/null | sort -h | tail -n 50
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn80_i13_c
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn80_i13_n
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn80_i20_c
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
28G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_fg_L1_0p5m
29G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_a_m1100z
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_18z_nb10p90
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_18z_nb20p75
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_18z_raw
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_sep2023_18z
34G	/home/mgeldokla/scratch/lisflood/amcnwm_v1
39G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_fg_L2_0p5m
41G	/home/mgeldokla/scratch/lisflood/inlets_v1
41G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120600_m0
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_any
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_t2
195G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_probe_d3_10m_sep2023
$ du -sh /home/mgeldokla/scratch/lisflood
7.6T	/home/mgeldokla/scratch/lisflood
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
2728766 q_fg_M1_1m_p2ref long RUNNING 3:01:22 1-00:00:00 compute-2-04 N/A
2728767 q_fg_M1_1m_p2chunk long RUNNING 3:01:22 1-00:00:00 compute-2-03 N/A
2728768 q_fg_M1_1m_p2c0 long RUNNING 3:01:22 1-00:00:00 compute-2-03 N/A
2728769 q_fg_M1_1m_p2c05 long RUNNING 3:01:22 1-00:00:00 compute-3-04 N/A
2728770 q_fg_M1_1m_p2c10 long RUNNING 3:01:22 1-00:00:00 compute-3-06 N/A
2728771 q_fg_M1_1m_p2c05blk long RUNNING 3:01:22 1-00:00:00 compute-3-07 N/A
2728450 q_fg_L1_2m_bi long RUNNING 3:31:25 1-00:00:00 compute-2-02 N/A
2728451 q_fg_L1_1m_bi long RUNNING 3:31:25 1-00:00:00 compute-2-03 N/A
2728454 q_fg_L2_2m_bi long RUNNING 3:31:25 1-00:00:00 compute-2-05 N/A
2728455 q_fg_L2_1m_bi long RUNNING 3:31:25 1-00:00:00 compute-2-05 N/A
2728459 q_fg_W1_1m_bi long RUNNING 3:31:25 1-00:00:00 compute-2-04 N/A
2600464 q_dm_sep2022_vp_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2680522 q_fg_L2_0p5m_post short PENDING 0:00 12:00:00 (DependencyNeverSatisfied) N/A
2680520 q_fg_L1_0p5m_post short PENDING 0:00 12:00:00 (DependencyNeverSatisfied) N/A
2681622 q_fg_readout_L2_c short PENDING 0:00 1:00:00 (DependencyNeverSatisfied) N/A
2681621 q_fg_readout_L1_c short PENDING 0:00 1:00:00 (Dependency) N/A
2727467_[1-7] q_fcd3_forecast_d3_2026120900 short PENDING 0:00 3:00:00 (Priority) gres/gpu:1
2727468_7 q_fcd3_forecast_d3_2026120900_post short PENDING 0:00 8:00:00 (Dependency) N/A
2727468_6 q_fcd3_forecast_d3_2026120900_post short PENDING 0:00 8:00:00 (Dependency) N/A
2727468_5 q_fcd3_forecast_d3_2026120900_post short PENDING 0:00 8:00:00 (Dependency) N/A
2727468_4 q_fcd3_forecast_d3_2026120900_post short PENDING 0:00 8:00:00 (Dependency) N/A
2727468_3 q_fcd3_forecast_d3_2026120900_post short PENDING 0:00 8:00:00 (Dependency) N/A
2727468_2 q_fcd3_forecast_d3_2026120900_post short PENDING 0:00 8:00:00 (Dependency) N/A
2727468_1 q_fcd3_forecast_d3_2026120900_post short PENDING 0:00 8:00:00 (Dependency) N/A
2728460 q_fg_W1_readout_bi short PENDING 0:00 30:00 (Dependency) N/A
2728456 q_fg_L2_readout_bi short PENDING 0:00 30:00 (Dependency) N/A
2728452 q_fg_L1_readout_bi short PENDING 0:00 30:00 (Dependency) N/A
2728772 q_fg_M1_p2check short PENDING 0:00 1:00:00 (Dependency) N/A
2730033 flood_queue short PENDING 0:00 20:00 (BeginTime) N/A
2730034 q_diag_m1bi_rain short RUNNING 0:31 30:00 compute-2-08 N/A
array tasks expanded: 36, job records: 30
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2600464 short     mgeldokl     151277          0      87116      63156          6       1000
        2680520 short     mgeldokl      92395          0      28234      63156          6       1000
        2680522 short     mgeldokl      92395          0      28234      63156          6       1000
        2681621 short     mgeldokl      91496          0      27336      63156          5       1000
        2681622 short     mgeldokl      91496          0      27336      63156          5       1000
        2727467 short     mgeldokl      65653          0       1492      63156          6       1000
        2727468 short     mgeldokl      65653          0       1492      63156          6       1000
        2727470 short     mgeldokl      65653          0       1492      63156          6       1000
        2727471 short     mgeldokl      65653          0       1492      63156          6       1000
        2727472 short     mgeldokl      65653          0       1492      63156          6       1000
        2727473 short     mgeldokl      65653          0       1492      63156          6       1000
        2727474 short     mgeldokl      65653          0       1492      63156          6       1000
        2727475 short     mgeldokl      65653          0       1492      63156          6       1000
        2728452 short     mgeldokl      65200          0       1040      63156          5       1000
        2728456 short     mgeldokl      65200          0       1040      63156          5       1000
        2728460 short     mgeldokl      65200          0       1040      63156          5       1000
        2728772 short     mgeldokl      65051          0        891      63156          5       1000
        2730033 short     mgeldokl      64160          0          0      63156          5       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G mixed
      4 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G mixed-
      4 aswin-02 EPYC-7543 (null) mixed
      3 aswin-06 EPYC-7543 (null) reserved
      1 compute-2-05 EPYC-7543,AMD (null) allocated
      7 compute-2-01 EPYC-7543,AMD (null) mixed
      8 compute-3-01 EPYC-9654,AMD (null) mixed
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G mixed-
      2 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G mixed-
      1 compute-4-05 Intel,6767P (null) allocated
      2 compute-4-01 Intel,6767P (null) idle
      4 compute-4-02 Intel,6767P (null) mixed
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G mixed
      1 gpu-5-24 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G drained
     11 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed-
      1 gpu-6-17 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G drained
     19 gpu-6-01 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed-
      1 gpu-3-01 V100 gpu:V100:10(S:0-1),gpumem:no_consume:32G drained
      1 $ sinfo -N -p short -o %N %f %G %T --noheader
$ squeue -p short -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2413510 ttjokro 173745 N/A DependencyNeverSatisfied
2589697 zhuang5 158057 N/A Dependency
2210407 zhuang5 158057 N/A DependencyNeverSatisfied
2210346 zhuang5 158057 N/A DependencyNeverSatisfied
2600464 mgeldokla 151277 N/A DependencyNeverSatisfied
2422034 bluitel 145761 N/A DependencyNeverSatisfied
2426714 aakarande 107236 N/A DependencyNeverSatisfied
2426715 aakarande 107234 N/A Dependency
2426647 aakarande 107234 N/A DependencyNeverSatisfied
2684774 vajagadeesh 95375 N/A DependencyNeverSatisfied
2680522 mgeldokla 92395 N/A DependencyNeverSatisfied
2680520 mgeldokla 92395 N/A DependencyNeverSatisfied
2681622 mgeldokla 91496 N/A DependencyNeverSatisfied
2681621 mgeldokla 91496 N/A Dependency
2691966 vajagadeesh 88809 N/A DependencyNeverSatisfied
2692331 vajagadeesh 88568 N/A DependencyNeverSatisfied
2694798 vajagadeesh 86900 N/A DependencyNeverSatisfied
2670686_[2-5] rvwani 86872 gres/gpu:4 Resources
2618167_4 rvwani 82870 gres/gpu:4 Priority
2725937_[0-11,27-42,46-48%2] ejchocanocoralla 82773 gres/gpu:H200:1 Priority
2725947_[12-26,43-45%2] ejchocanocoralla 82769 gres/gpu:H200:1 Dependency
2725958 ejchocanocoralla 82758 N/A Dependency
2725973 ejchocanocoralla 82743 N/A Dependency
2725989 ejchocanocoralla 82737 N/A Dependency
2725994 ejchocanocoralla 82732 N/A Dependency
2725993 ejchocanocoralla 82732 N/A Dependency
2726005 ejchocanocoralla 82701 N/A Dependency
2726008 ejchocanocoralla 82698 N/A Dependency
2726038 cdgleaton 80596 gres/gpu:H200:1 Priority
2618167_5 rvwani 80065 gres/gpu:4 Priority
2728050 mbansal2 79800 gres/gpu:H200:1 Priority
2729298 mbansal2 79053 gres/gpu:H200:1 Priority
2726682 jchang2 71011 gres/gpu:1,gres/gpumem:80G Priority
2727725 wgerych 70626 N/A Dependency
2727724 wgerych 70626 N/A Dependency
2727723 wgerych 70626 N/A Dependency
2727722 wgerych 70626 gres/gpu:1,gres/gpumem:48G Dependency
2727721 wgerych 70626 gres/gpu:1,gres/gpumem:48G Dependency
2727717 wgerych 70626 N/A Dependency
2727716 wgerych 70626 N/A Dependency
2727714 wgerych 70626 gres/gpu:1,gres/gpumem:48G Dependency
2727709 wgerych 70626 N/A Dependency
2727708 wgerych 70626 N/A Dependency
2727706 wgerych 70626 gres/gpu:1,gres/gpumem:48G Dependency
2727701 wgerych 70626 N/A Dependency
2727700 wgerych 70626 N/A Dependency
2727699 wgerych 70626 N/A Dependency
2727698 wgerych 70626 gres/gpu:1,gres/gpumem:48G Dependency
2727697 wgerych 70626 gres/gpu:1,gres/gpumem:48G Dependency
2712496 mataeikachooei 70060 gres/gpu:4 Priority
2596010_11 rvwani 70005 gres/gpu:4 Priority
2729750 jchang2 69374 gres/gpu:1,gres/gpumem:80G Dependency
2729749 jchang2 69374 gres/gpu:1,gres/gpumem:80G Dependency
2715896 lxu7 66615 gres/gpu:1 Priority
2715895 lxu7 66615 gres/gpu:1 Priority
2715894 lxu7 66615 gres/gpu:1 Priority
2727467_[1-7] mgeldokla 65653 gres/gpu:1 Priority
2727468_7 mgeldokla 65653 N/A Dependency
2727468_6 mgeldokla 65653 N/A Dependency
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2728436 jwang30 80902 gres/gpu:1,gres/gpumem:45G Dependency
2728435 jwang30 80902 gres/gpu:1,gres/gpumem:45G Dependency
2729676 wzhao8 72560 gres/gpu:L40S:1 Nodes required for job are DOWN, DRAINED or reserved for jobs in higher priority partitions
2730029 wzhao8 72232 gres/gpu:1,gres/gpumem:43G Priority
2726986_[11] cgaddipati 15854 gres/gpu:L40S:1 Dependency
2726140 qli7 13025 gres/gpu:A100:1 Priority
2726171 qli7 13004 gres/gpu:A100:1 Priority
2726170 qli7 13004 gres/gpu:A100:1 Priority
2726169 qli7 13004 gres/gpu:A100:1 Priority
2726168 qli7 13003 gres/gpu:A100:1 Priority
2726370 qli7 12930 gres/gpu:H100:1 Priority
2726369 qli7 12930 gres/gpu:H100:1 Priority
2726368 qli7 12929 gres/gpu:H100:1 Priority
2726367 qli7 12929 gres/gpu:H100:1 Priority
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
     29 N/A compute-4-05
      9 N/A compute-2-07
      7 N/A compute-2-06
      5 N/A compute-2-08
      5 N/A compute-2-04
      4 N/A compute-2-05
      4 N/A compute-2-01
      3 gres/gpu:L40S:1 gpu-5-22
      3 gres/gpu:1,gres/gpumem:45G gpu-5-43
      3 gres/gpu:1 gpu-4-11
      3 N/A compute-4-08
      3 N/A compute-4-07
      3 N/A compute-3-02
      2 gres/gpu:L40S:1 gpu-5-44
      2 gres/gpu:L40S:1 gpu-5-41
      2 gres/gpu:L40S:1 gpu-5-28
      2 gres/gpu:L40S:1 gpu-5-27
      2 gres/gpu:L40S:1 gpu-5-21
      2 gres/gpu:4 gpu-5-32
      2 gres/gpu:4 gpu-5-31
      2 gres/gpu:1,gres/gpumem:48G gpu-5-26
      2 gres/gpu:1,gres/gpumem:48G gpu-4-12
      2 gres/gpu:1 gpu-6-15
      2 gres/gpu:1 gpu-6-12
      2 gres/gpu:1 gpu-6-06
      2 gres/gpu:1 gpu-5-27
      2 gres/gpu:1 gpu-5-25
      2 gres/gpu:1 gpu-4-15
      2 gres/gpu:1 gpu-4-12
      2 N/A compute-3-06
$ sinfo -p short -N -o %N %G %C %T --noheader
aswin-02 (null) 6/58/0/64 mixed
aswin-03 (null) 6/58/0/64 mixed
aswin-04 (null) 6/58/0/64 mixed
aswin-05 (null) 6/58/0/64 mixed
aswin-06 (null) 0/64/0/64 reserved
aswin-07 (null) 0/64/0/64 reserved
aswin-08 (null) 0/64/0/64 reserved
compute-2-01 (null) 49/15/0/64 mixed
compute-2-02 (null) 39/25/0/64 mixed
compute-2-03 (null) 52/12/0/64 mixed
compute-2-04 (null) 56/8/0/64 mixed
compute-2-05 (null) 64/0/0/64 allocated
compute-2-06 (null) 57/7/0/64 mixed
compute-2-07 (null) 52/12/0/64 mixed
compute-2-08 (null) 60/4/0/64 mixed
compute-3-01 (null) 98/94/0/192 mixed
compute-3-02 (null) 184/8/0/192 mixed
compute-3-03 (null) 178/14/0/192 mixed
compute-3-04 (null) 172/20/0/192 mixed
compute-3-05 (null) 48/144/0/192 mixed
compute-3-06 (null) 106/86/0/192 mixed
compute-3-07 (null) 105/87/0/192 mixed
compute-3-08 (null) 128/64/0/192 mixed
compute-4-01 (null) 0/128/0/128 idle
compute-4-02 (null) 64/64/0/128 mixed
compute-4-03 (null) 0/128/0/128 idle
compute-4-05 (null) 128/0/0/128 allocated
compute-4-06 (null) 63/65/0/128 mixed
compute-4-07 (null) 103/25/0/128 mixed
compute-4-08 (null) 127/1/0/128 mixed
gpu-3-01 gpu:V100:10(S:0-1),gpumem:no_consume:32G 0/0/80/80 drained
gpu-4-11 gpu:A100:4,gpumem:no_consume:80G 40/24/0/64 mixed-
gpu-4-12 gpu:A100:4,gpumem:no_consume:80G 32/32/0/64 mixed-
gpu-4-14 gpu:A100:4,gpumem:no_consume:80G 36/28/0/64 mixed-
gpu-4-15 gpu:A100:4,gpumem:no_consume:80G 20/44/0/64 mixed-
gpu-5-11 gpu:H100:4(S:0-1),gpumem:no_consume:80G 16/112/0/128 mixed-
gpu-5-21 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 22/74/0/96 mixed-
gpu-5-22 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 20/76/0/96 mixed-
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 16/80/0/96 mixed-
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 drained
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 32/64/0/96 mixed-
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 18/78/0/96 mixed-
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 28/68/0/96 mixed-
gpu-5-28 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 32/64/0/96 mixed-
gpu-5-31 gpu:H200:8(S:0-1),gpumem:no_consume:141G 32/96/0/128 mixed-
gpu-5-32 gpu:H200:8(S:0-1),gpumem:no_consume:141G 32/96/0/128 mixed-
gpu-5-41 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 24/72/0/96 mixed-
gpu-5-42 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 20/76/0/96 mixed-
gpu-5-43 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 28/68/0/96 mixed-
gpu-5-44 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 18/78/0/96 mixed-
gpu-6-01 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-02 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-03 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 40/56/0/96 mixed-
gpu-6-04 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-05 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 6/90/0/96 mixed-
gpu-6-06 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 24/72/0/96 mixed-
gpu-6-07 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 36/60/0/96 mixed-
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 6/90/0/96 mixed-
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 40/56/0/96 mixed-
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 10/86/0/96 mixed-
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 10/86/0/96 mixed-
gpu-6-14 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed-
gpu-6-15 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed-
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 drained
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 10/86/0/96 mixed-
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 36/60/0/96 mixed-
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 6/90/0/96 mixed
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 8/104/0/112 mixed
```

## tail $LF_WORK/run_aug2023b_proto_fg_M1_5m_bi/out/w9_log.txt

```
$ tail -n 400 /home/mgeldokla/scratch/lisflood/run_aug2023b_proto_fg_M1_5m_bi/out/w9_log.txt
03:38:18 w9 LISFLOOD-FP benchmark: sep2023_proto_fg_L1_2m_bi box (176600.0, 918400.0, 179000.0, 920800.0) res 2.0 m, 36 h from 2023-09-11T16:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
03:38:18 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
03:38:18 w9 LISFLOOD-FP benchmark: sep2023_proto_fg_L1_5m_bi box (176600.0, 918400.0, 179000.0, 920800.0) res 5.0 m, 36 h from 2023-09-11T16:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
03:38:18 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
03:38:18 probe failed, assuming forward / y-ascending / mm: FileExistsError(17, 'File exists')
03:38:18 elevation: 2 tiles of 10 m
03:38:18 probe: {'quadrants': {'NW': 0.05369, 'NE': 0.00894, 'SW': 0.00894, 'SE': 0.00031}, 'flip_y': False, 'flip_x': False, 'scale': 1.0, 'probe_B_ratio': 1.0, 'convention': 'forward'}
03:38:18 LF_FINE_DEM: L1_5m.npz at 5 m, 480 x 480 cells; 10 m layers repeated x2
03:38:18 edges (raw DEM at RES): N: nan 0, z 118.8..195.8, median 140.3, >1 m below inner 3 | S: nan 0, z 109.1..230.1, median 148.0, >1 m below inner 4 | W: nan 0, z 157.4..230.1, median 198.5, >1 m below inner 12 | E: nan 0, z 98.7..125.5, median 117.8, >1 m below inner 48
03:38:18 row 0 (north edge) every 20th cell: 195.8 179.3 164.0 141.5 136.9 140.9 145.4 145.5 147.2 151.1 142.0 148.3 149.2 145.8 139.0 135.2 132.9 131.6 128.9 127.7 123.5 122.0 120.0 119.0
03:38:18 row 1 every 20th cell: 196.4 179.3 164.3 141.2 136.4 141.8 146.0 145.4 147.2 151.2 141.9 148.3 149.1 145.8 138.9 134.5 133.0 131.5 128.9 127.9 124.0 122.2 120.1 119.0
03:38:18 grid 480 x 480 = 0.23 M cells at 5 m; sea 0.0%
03:38:19 w9 LISFLOOD-FP benchmark: sep2023_proto_fg_L2_2m_bi box (173800.0, 915300.0, 177200.0, 917700.0) res 2.0 m, 36 h from 2023-09-11T16:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
03:38:19 w9 LISFLOOD-FP benchmark: sep2023_proto_fg_L2_1m_bi box (173800.0, 915300.0, 177200.0, 917700.0) res 1.0 m, 36 h from 2023-09-11T16:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
03:38:19 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
03:38:19 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
03:38:19 probe failed, assuming forward / y-ascending / mm: FileExistsError(17, 'File exists')
03:38:19 NLCD impervious: 2/2 tiles, mean 13.4% paved
03:38:19 elevation: 2 tiles of 10 m
03:38:19 LF_FINE_DEM: L1_2m.npz at 2 m, 1200 x 1200 cells; 10 m layers repeated x5
03:38:19 edges (raw DEM at RES): N: nan 0, z 118.8..196.1, median 140.3, >1 m below inner 0 | S: nan 0, z 109.0..230.5, median 148.1, >1 m below inner 3 | W: nan 0, z 157.4..230.5, median 198.5, >1 m below inner 0 | E: nan 0, z 98.6..125.5, median 117.7, >1 m below inner 47
03:38:19 row 0 (north edge) every 20th cell: 196.1 191.1 181.5 176.3 174.4 164.3 151.9 143.0 139.8 137.8 137.2 136.5 137.3 143.6 145.5 145.1 144.5 144.9 145.9 147.8 147.2 147.1 149.3 149.5 148.3 142.0 140.8 143.5 149.6 152.0 149.3 147.3 146.8 145.0 141.9 139.1 138.0 134.9 135.2 133.7 132.9 131.9 131.6 131.5 131.6 129.0 128.8 128.9 126.4 124.5 123.5 122.9 122.7 121.6 120.9 120.0 119.3 118.8 119.1 1
03:38:19 row 1 every 20th cell: 196.3 191.3 181.4 176.6 174.5 164.4 152.2 142.9 139.4 137.9 136.9 136.6 137.4 143.7 145.7 145.6 144.4 144.9 146.0 147.8 147.2 147.1 149.2 149.6 148.3 142.1 140.7 143.5 149.5 152.0 149.2 147.3 147.0 144.9 141.7 139.0 137.9 134.8 135.1 133.6 133.0 131.8 131.6 131.5 131.6 128.9 129.1 129.0 126.5 125.0 123.7 123.2 122.8 121.6 120.9 120.1 119.4 118.9 119.1 119.1
03:38:19 grid 1200 x 1200 = 1.44 M cells at 2 m; sea 0.0%
03:38:19 w9 LISFLOOD-FP benchmark: aug2023b_proto_fg_M1_1m_bi box (196200.0, 898000.0, 198800.0, 900400.0) res 1.0 m, 18 h from 2023-08-18T05:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
03:38:19 w9 LISFLOOD-FP benchmark: aug2023b_proto_fg_M1_2m_bi box (196200.0, 898000.0, 198800.0, 900400.0) res 2.0 m, 18 h from 2023-08-18T05:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
03:38:19 w9 LISFLOOD-FP benchmark: aug2023b_proto_fg_M1_5m_bi box (196200.0, 898000.0, 198800.0, 900400.0) res 5.0 m, 18 h from 2023-08-18T05:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
03:38:19 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
03:38:19 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
03:38:19 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
03:38:19 probe failed, assuming forward / y-ascending / mm: FileExistsError(17, 'File exists')
03:38:19 probe failed, assuming forward / y-ascending / mm: FileExistsError(17, 'File exists')
03:38:19 elevation: 1 tiles of 10 m
03:38:19 probe: {'quadrants': {'NW': 0.05369, 'NE': 0.00894, 'SW': 0.00894, 'SE': 0.00031}, 'flip_y': False, 'flip_x': False, 'scale': 1.0, 'probe_B_ratio': 1.0, 'convention': 'forward'}
03:38:19 NLCD impervious: 2/2 tiles, mean 13.4% paved
03:38:19 w9 LISFLOOD-FP benchmark: aug2021_proto_fg_W1_5m_bi box (172800.0, 887000.0, 175200.0, 889400.0) res 5.0 m, 18 h from 2021-08-19T09:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
03:38:19 w9 LISFLOOD-FP benchmark: aug2021_proto_fg_W1_1m_bi box (172800.0, 887000.0, 175200.0, 889400.0) res 1.0 m, 18 h from 2021-08-19T09:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
03:38:19 w9 LISFLOOD-FP benchmark: aug2021_proto_fg_W1_2m_bi box (172800.0, 887000.0, 175200.0, 889400.0) res 2.0 m, 18 h from 2021-08-19T09:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
03:38:19 LF_FINE_DEM: L2_2m.npz at 2 m, 1200 x 1700 cells; 10 m layers repeated x5
0s
03:38:19 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
03:38:19 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
03:38:19 w9 LISFLOOD-FP benchmark: sep2023_proto_fg_L1_1m_bi box (176600.0, 918400.0, 179000.0, 920800.0) res 1.0 m, 36 h from 2023-09-11T16:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
>1 m below inner 2
03:38:19 w9 LISFLOOD-FP benchmark: sep2023_proto_fg_L2_5m_bi box (173800.0, 915300.0, 177200.0, 917700.0) res 5.0 m, 36 h from 2023-09-11T16:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
79.2 278.2 275.5 273.9 274.1 274.9 274.6 274.6 274.2 274.5 274.6 280.5 285.3 299.0 309.1 319.3 319.0 317.0 314.7 310.9 307.5 299.5 285.0 271.2 263.8 252.4 244.0 241.0 239.2 236.2 232.8 232.1 232.5 239.5 247.9 261.6 262.7 259.5 253.5 245.6 242.9 232.7 226.3 222.7 218.1 213.7 207.4 200.0 195.8 193.0
03:38:19 row 1 every 20th cell: 255.6 254.9 254.4 252.2 251.8 252.3 252.1 252.2 253.9 256.6 257.6 260.0 261.6 262.5 262.3 261.9 261.9 261.7 261.9 262.5 263.0 262.9 262.9 263.1 263.9 266.4 270.8 275.0 276.3 277.4 277.9 278.5 279.2 279.0 279.3 279.0 278.0 275.5 273.8 274.1 274.8 274.6 274.6 274.3 274.4 274.6 280.4 285.0 298.2 308.6 319.0 319.0 316.8 314.9 310.9 307.7 299.5 285.1 271.3 264.1 252.2 24
03:38:19 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
03:38:19 probe failed, assuming forward / y-ascending / mm: FileExistsError(17, 'File exists')
03:38:19 probe failed, assuming forward / y-ascending / mm: FileExistsError(17, 'File exists')
03:38:19 grid 1200 x 1700 = 2.04 M cells at 2 m; sea 0.0%
03:38:19 LF_FINE_CHAN: 2,355 channel cells from L1_flowlines.json (width >= 0.71 x RES)
03:38:19 channels: 2,355 cells burnt, mean 0.45 m (volume-equivalent)
03:38:20 elevation: 1 tiles of 10 m
03:38:20 NLCD impervious: 1/1 tiles, mean 43.1% paved
03:38:20 crossings: 24 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 11 notches joined to their outlet (46 cells)
03:38:20 probe failed, assuming forward / y-ascending / mm: FileExistsError(17, 'File exists')
03:38:20 elevation: 2 tiles of 10 m
03:38:20 elevation: 2 tiles of 10 m
03:38:20 elevation: 2 tiles of 10 m
03:38:20 probe: {'quadrants': {'NW': 0.05369, 'NE': 0.00894, 'SW': 0.00894, 'SE': 0.00031}, 'flip_y': False, 'flip_x': False, 'scale': 1.0, 'probe_B_ratio': 1.0, 'convention': 'forward'}
03:38:20 LF_FINE_DEM: M1_5m.npz at 5 m, 480 x 520 cells; 10 m layers repeated x2
03:38:20 edges (raw DEM at RES): N: nan 0, z 92.0..135.4, median 113.5, >1 m below inner 11 | S: nan 0, z 76.2..121.2, median 82.0, >1 m below inner 8 | W: nan 0, z 98.3..136.5, median 115.2, >1 m below inner 17 | E: nan 0, z 76.2..105.8, median 80.5, >1 m below inner 2
03:38:20 row 0 (north edge) every 20th cell: 132.5 133.6 134.0 133.4 130.8 129.4 116.6 113.5 113.4 114.8 115.4 118.8 126.5 127.6 114.1 103.8 104.4 105.6 109.6 110.8 112.5 109.7 95.6 92.0 96.9 94.8
03:38:20 row 1 every 20th cell: 132.4 133.5 133.9 133.4 131.3 130.0 116.5 113.4 113.7 114.3 115.4 118.8 126.4 127.1 113.5 103.4 104.0 105.4 109.5 110.8 112.6 112.0 95.4 91.7 96.3 94.8
03:38:20 grid 480 x 520 = 0.25 M cells at 5 m; sea 0.0%
03:38:20 LF_FINE_DEM: M1_2m.npz at 2 m, 1200 x 1300 cells; 10 m layers repeated x5
03:38:20 edges (raw DEM at RES): N: nan 0, z 92.1..135.5, median 113.4, >1 m below inner 9 | S: nan 0, z 76.2..121.5, median 82.0, >1 m below inner 0 | W: nan 0, z 98.4..136.6, median 115.1, >1 m below inner 0 | E: nan 0, z 76.2..106.3, median 80.5, >1 m below inner 0
03:38:20 row 0 (north edge) every 20th cell: 132.6 132.8 134.7 134.4 134.8 133.9 132.3 133.2 131.3 129.0 130.5 129.3 130.7 127.6 122.6 116.6 113.8 113.4 113.5 113.4 113.4 113.4 113.8 114.4 114.7 115.4 117.2 119.3 120.3 123.7 126.5 129.7 130.7 126.3 122.0 114.6 108.3 104.7 102.2 101.4 104.6 106.2 106.1 106.2 109.4 109.6 109.9 110.6 111.0 112.4 112.5 111.8 112.6 101.7 96.7 96.0 94.7 93.1 92.4 94.7 9
03:38:20 elevation: 1 tiles of 10 m
5 132.7 134.5 134.3 134.8 134.1 132.3 133.1 131.2 129.1 130.7 129.8 130.8 128.2 122.7 116.6 113.8 113.5 113.5 113.4 113.4 113.4 113.3 114.4 114.7 115.5 117.2 119.2 120.1 123.7 126.5 129.5 130.4 126.2 121.9 114.3 108.1 104.6 102.2 101.2 104.4 106.2 106.0 106.1 109.4 109.6 109.8 110.6 111.0 112.4 112.5 112.7 112.5 102.0 96.8 95.5 94.6 92.8 92.4 94.6 96.8 94.5 94.7 94.9 97.5
03:38:20 elevation: 1 tiles of 10 m
03:38:20 LF_FINE_CHAN: 11,599 channel cells from L1_flowlines.json (width >= 0.71 x RES)
03:38:20 grid 1200 x 1300 = 1.56 M cells at 2 m; sea 0.0%
03:38:20 channels: 11,599 cells burnt, mean 0.52 m (volume-equivalent)
03:38:20 elevation: 1 tiles of 10 m
03:38:20 elevation: 2 tiles of 10 m
03:38:20 LF_FINE_DEM: L2_1m.npz at 1 m, 2400 x 3400 cells; 10 m layers repeated x10
03:38:20 edges (raw DEM at RES): N: nan 0, z 185.6..320.1, median 262.3, >1 m below inner 0 | S: nan 0, z 194.5..321.2, median 259.3, >1 m below inner 0 | W: nan 0, z 228.6..275.6, median 237.5, >1 m below inner 0 | E: nan 0, z 177.6..223.9, median 193.5, >1 m below inner 0
03:38:20 row 0 (north edge) every 20th cell: 255.6 255.3 254.8 254.8 254.6 253.4 252.3 252.0 251.6 251.7 252.5 252.1 252.1 252.0 252.1 253.1 254.0 255.2 256.7 256.5 257.6 259.2 260.0 260.9 261.5 262.1 262.5 262.5 262.2 262.1 261.8 261.8 261.8 261.8 261.7 261.9 262.0 262.1 262.4 262.8 262.9 262.6 262.8 262.8 262.9 262.9 262.9 263.1 263.7 264.7 266.0 267.8 270.7 273.9 274.5 275.3 276.2 276.9 277.3 2
03:38:20 row 1 every 20th cell: 255.7 255.2 254.8 254.8 254.5 253.4 252.3 252.0 251.6 251.7 252.4 252.1 252.1 252.0 252.1 252.9 253.9 255.2 256.6 256.4 257.6 259.2 260.0 260.9 261.6 262.1 262.4 262.4 262.2 262.1 261.8 261.8 261.8 261.9 261.7 261.9 262.0 262.1 262.4 262.8 263.0 262.7 262.9 262.8 262.9 263.0 263.0 263.1 263.7 264.7 266.0 267.9 270.7 274.2 274.7 275.3 276.2 276.9 277.4 277.7 278.0 27
03:38:20 elevation: 1 tiles of 10 m
03:38:20 grid 2400 x 3400 = 8.16 M cells at 1 m; sea 0.0%
03:38:20 LF_FINE_DEM: W1_5m.npz at 5 m, 480 x 480 cells; 10 m layers repeated x2
03:38:20 edges (raw DEM at RES): N: nan 0, z 137.0..171.3, median 155.7, >1 m below inner 15 | S: nan 0, z 142.8..213.8, median 174.6, >1 m below inner 5 | W: nan 0, z 140.5..163.6, median 148.9, >1 m below inner 15 | E: nan 0, z 133.7..173.1, median 141.7, >1 m below inner 18
03:38:20 row 0 (north edge) every 20th cell: 147.4 148.4 152.4 151.8 153.2 156.3 162.2 163.5 168.3 169.8 167.4 159.4 160.8 160.0 162.8 164.0 162.9 155.1 146.5 141.8 137.4 137.3 137.7 139.1
03:38:20 row 1 every 20th cell: 147.5 148.3 152.6 151.9 153.3 156.6 162.1 163.4 168.5 170.0 167.1 159.0 161.1 160.5 163.4 164.1 162.8 155.8 146.3 141.8 137.4 137.2 137.7 138.7
03:38:20 grid 480 x 480 = 0.23 M cells at 5 m; sea 0.0%
s; 10 m layers repeated x10
03:38:20 edges (raw DEM at RES): N: nan 0, z 92.1..135.5, median 113.4, >1 m below inner 0 | S: nan 0, z 76.2..121.5, median 82.0, >1 m below inner 0 | W: nan 0, z 98.4..136.6, median 115.0, >1 m below inner 0 | E: nan 0, z 76.2..106.5, median 80.5, >1 m below inner 0
03:38:20 row 0 (north edge) every 20th cell: 132.6 132.6 132.8 134.0 134.7 133.7 134.4 135.2 134.9 133.6 133.9 132.3 132.3 132.8 133.2 133.4 131.4 129.9 129.1 129.0 130.4 130.2 129.1 130.0 130.7 129.2 127.5 125.7 122.9 119.8 116.6 114.8 113.9 113.6 113.4 113.5 113.5 113.6 113.4 113.4 113.4 113.4 113.4 113.5 113.7 115.0 114.4 114.6 114.7 115.0 115.4 117.2 117.2 118.0 119.3 118.9 120.4 121.5 123.7 1
03:38:20 row 1 every 20th cell: 132.6 132.5 132.7 134.0 134.6 133.7 134.4 135.3 134.9 133.6 134.0 132.4 132.3 132.7 133.2 133.5 131.3 129.9 129.1 129.1 130.6 130.4 129.5 130.3 130.7 129.7 127.9 125.9 122.9 120.0 116.6 114.8 113.8 113.6 113.5 113.5 113.5 113.6 113.4 113.5 113.3 113.4 113.4 113.5 113.3 114.9 114.4 114.6 114.7 114.9 115.4 117.2 117.2 118.0 119.2 118.8 120.2 121.5 123.7 125.6 126.5 12
03:38:20 LF_FINE_DEM: L2_5m.npz at 5 m, 480 x 680 cells; 10 m layers repeated x2
03:38:20 edges (raw DEM at RES): N: nan 0, z 185.8..319.8, median 262.3, >1 m below inner 15 | S: nan 0, z 194.5..321.2, median 259.3, >1 m below inner 29 | W: nan 0, z 228.6..275.7, median 237.3, >1 m below inner 27 | E: nan 0, z 177.8..223.9, median 193.7, >1 m below inner 21
03:38:20 crossings: 24 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 13 notches joined to their outlet (135 cells)
03:38:20 row 0 (north edge) every 20th cell: 255.5 253.1 252.3 253.0 257.8 262.2 261.9 261.8 262.9 263.0 266.5 275.4 278.0 279.4 279.1 274.4 274.8 274.3 274.6 291.2 319.2 315.2 307.5 277.2 251.6 240.0 232.7 234.4 261.8 257.3 243.1 225.1 213.6 197.6
03:38:20 NLCD impervious: 2/2 tiles, mean 12.6% paved
03:38:20 LF_FINE_DEM: W1_2m.npz at 2 m, 1200 x 1200 cells; 10 m layers repeated x5
.0 263.2 266.9 275.7 278.0 279.2 278.9 274.2 274.7 274.3 274.5 290.0 318.3 314.9 307.8 277.2 251.4 240.3 232.9 234.2 261.9 258.2 244.0 225.0 214.0 197.3
03:38:20 grid 2400 x 2600 = 6.24 M cells at 1 m; sea 0.0%
 median 155.6, >1 m below inner 5 | S: nan 0, z 142.8..213.8, median 174.7, >1 m below inner 0 | W: nan 0, z 140.5..163.7, median 148.9, >1 m below inner 18 | E: nan 0, z 133.7..173.0, median 141.7, >1 m below inner 9
03:38:20 row 0 (north edge) every 20th cell: 147.0 147.7 148.1 148.7 152.9 152.4 149.0 151.6 151.8 152.3 153.0 153.0 155.1 157.1 159.4 162.3 161.3 162.7 164.4 167.6 168.2 170.3 170.5 169.8 167.7 167.6 166.0 163.5 158.4 157.2 160.7 160.2 159.2 160.1 162.3 161.9 162.5 162.4 164.7 165.6 163.1 160.6 156.2 153.7 150.0 146.7 144.8 142.8 139.0 151.2 137.4 137.1 137.3 137.3 137.5 137.7 138.5 138.3 138.0 1
03:38:20 grid 480 x 680 = 0.33 M cells at 5 m; sea 0.0%
152.9 152.5 148.8 151.7 151.9 152.4 153.2 153.1 155.2 157.1 159.5 162.2 161.3 162.5 164.6 167.6 168.2 170.2 170.7 170.0 167.8 167.3 166.0 163.6 158.2 157.4 160.9 160.3 159.3 160.2 162.5 163.0 162.6 162.5 164.7 165.6 163.0 160.7 156.3 153.8 149.9 146.6 144.8 142.7 138.8 150.8 137.4 137.1 137.3 137.3 137.6 137.7 138.4 138.3 138.0 137.0
03:38:20 grid 1200 x 1200 = 1.44 M cells at 2 m; sea 0.0%
03:38:20 LF_FINE_CHAN: 4,909 channel cells from L2_flowlines.json (width >= 0.71 x RES)
03:38:20 channels: 4,909 cells burnt, mean 0.35 m (volume-equivalent)
03:38:20 NLCD impervious: 1/1 tiles, mean 43.1% paved
03:38:21 NLCD impervious: 1/1 tiles, mean 49.4% paved
03:38:21 NLCD impervious: 1/1 tiles, mean 49.4% paved
03:38:21 NLCD impervious: 1/1 tiles, mean 43.1% paved
03:38:21 NLCD impervious: 2/2 tiles, mean 12.6% paved
03:38:21 crossings: 3 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 2 notches joined to their outlet (8 cells)
03:38:21 LF_FINE_DEM: W1_1m.npz at 1 m, 2400 x 2400 cells; 10 m layers repeated x10
03:38:21 edges (raw DEM at RES): N: nan 0, z 137.0..171.3, median 155.6, >1 m below inner 2 | S: nan 0, z 142.8..213.8, median 174.7, >1 m below inner 0 | W: nan 0, z 140.5..163.8, median 148.8, >1 m below inner 5 | E: nan 0, z 133.7..173.0, median 141.8, >1 m below inner 0
03:38:21 row 0 (north edge) every 20th cell: 146.9 147.8 147.8 147.8 148.2 148.5 148.7 152.6 152.9 152.8 152.4 151.5 149.1 149.1 151.6 151.7 151.7 152.2 152.3 152.3 152.9 153.4 153.0 153.7 155.1 156.0 157.1 158.1 159.3 161.8 162.3 161.7 161.4 161.4 162.7 163.8 164.3 165.2 167.6 167.9 168.2 169.2 170.2 171.3 170.5 169.6 169.8 168.8 167.8 167.5 167.6 167.7 166.0 165.3 163.5 160.5 158.8 158.3 157.1 1
03:38:21 row 1 every 20th cell: 147.0 147.8 147.7 147.8 148.1 148.5 148.7 152.7 152.9 152.8 152.4 151.5 149.0 149.2 151.6 151.7 151.8 152.2 152.3 152.3 153.0 153.4 153.1 153.7 155.1 156.0 157.1 158.5 159.4 161.9 162.3 161.7 161.3 161.4 162.6 163.8 164.4 165.4 167.6 167.9 168.2 169.2 170.3 171.3 170.6 169.6 169.9 168.9 167.7 167.6 167.5 167.7 166.0 165.3 163.6 159.7 158.5 158.3 157.2 159.7 160.7 16
03:38:21 LF_FINE_DEM: L1_1m.npz at 1 m, 2400 x 2400 cells; 10 m layers repeated x10
03:38:21 edges (raw DEM at RES): N: nan 0, z 118.8..196.2, median 140.3, >1 m below inner 0 | S: nan 0, z 109.0..230.6, median 148.1, >1 m below inner 0 | W: nan 0, z 157.4..230.6, median 198.5, >1 m below inner 0 | E: nan 0, z 98.5..125.5, median 117.6, >1 m below inner 2
03:38:21 row 0 (north edge) every 20th cell: 196.2 192.0 191.1 187.7 181.6 179.3 176.4 176.2 174.4 169.3 164.3 159.1 151.9 145.5 143.0 141.9 140.0 138.2 137.9 137.8 137.3 136.3 136.4 136.1 137.3 140.1 143.5 144.7 145.5 145.2 145.0 144.6 144.4 145.2 144.9 145.7 145.9 147.5 147.7 147.7 147.1 145.9 147.1 147.1 149.2 151.0 149.5 150.2 148.3 148.7 142.0 141.3 140.7 141.5 143.5 148.2 149.6 152.2 152.1 1
03:38:21 row 1 every 20th cell: 196.3 192.0 191.2 187.7 181.6 179.3 176.5 176.2 174.5 169.4 164.4 159.3 152.1 145.6 143.0 141.9 139.8 138.1 137.8 137.7 137.1 136.4 136.5 136.0 137.3 140.4 143.6 144.6 145.6 145.6 145.3 144.7 144.4 145.2 144.9 145.6 145.9 147.5 147.7 147.7 147.2 145.9 147.1 147.1 149.2 151.1 149.5 150.2 148.3 148.7 142.1 140.8 140.7 141.5 143.5 148.2 149.5 152.1 152.0 149.9 149.3 14
03:38:21 grid 2400 x 2400 = 5.76 M cells at 1 m; sea 0.0%
03:38:21 NLCD impervious: 1/1 tiles, mean 49.4% paved
03:38:21 NLCD impervious: 2/2 tiles, mean 13.4% paved
03:38:21 LF_FINE_CHAN: 3,265 channel cells from M1_flowlines.json (width >= 0.71 x RES)
03:38:21 channels: 3,265 cells burnt, mean 0.22 m (volume-equivalent)
03:38:21 LF_FINE_CHAN: 9,880 channel cells from M1_flowlines.json (width >= 0.71 x RES)
03:38:21 channels: 9,880 cells burnt, mean 0.33 m (volume-equivalent)
03:38:21 crossings: 18 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 10 notches joined to their outlet (32 cells)
03:38:21 crossings: 18 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 14 notches joined to their outlet (104 cells)
03:38:21 LF_FINE_CHAN: 2,628 channel cells from W1_flowlines.json (width >= 0.71 x RES)
03:38:21 channels: 2,628 cells burnt, mean 0.79 m (volume-equivalent)
03:38:21 LF_FINE_CHAN: 1,593 channel cells from L2_flowlines.json (width >= 0.71 x RES)
03:38:21 channels: 1,593 cells burnt, mean 0.23 m (volume-equivalent)
03:38:21 LF_FINE_CHAN: 16,423 channel cells from W1_flowlines.json (width >= 0.71 x RES)
03:38:21 channels: 16,423 cells burnt, mean 0.79 m (volume-equivalent)
03:38:21 LF_FINE_CHAN: 36,508 channel cells from M1_flowlines.json (width >= 0.71 x RES)
03:38:21 LF_FINE_CHAN: 18,737 channel cells from L2_flowlines.json (width >= 0.71 x RES)
03:38:21 channels: 36,508 cells burnt, mean 0.34 m (volume-equivalent)
03:38:21 channels: 18,737 cells burnt, mean 0.35 m (volume-equivalent)
03:38:22 crossings: 27 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 4 notches joined to their outlet (19 cells)
03:38:22 crossings: 27 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 4 notches joined to their outlet (51 cells)
03:38:22 crossings: 3 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 2 notches joined to their outlet (10 cells)
03:38:22 crossings: 18 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 14 notches joined to their outlet (224 cells)
03:38:22 crossings: 3 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 2 notches joined to their outlet (17 cells)
03:38:22 LF_FINE_CHAN: 65,695 channel cells from W1_flowlines.json (width >= 0.71 x RES)
03:38:22 channels: 65,695 cells burnt, mean 0.79 m (volume-equivalent)
03:38:22 LF_FINE_CHAN: 45,910 channel cells from L1_flowlines.json (width >= 0.71 x RES)
03:38:22 channels: 45,910 cells burnt, mean 0.52 m (volume-equivalent)
03:38:22 LF_BUILDING_ROAD_M=2: 13,339 road cells never raised
03:38:22 crossings: 27 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 5 notches joined to their outlet (108 cells)
03:38:22 crossings: 24 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 17 notches joined to their outlet (291 cells)
03:38:22 LF_BUILDINGS: 21,175 cells raised 10 m from 3,105 of 3,105 outlines (0.97 of the outline area as whole cells; 637 cells left open: river / water / notch)
03:38:23 LF_CHAN_ENFORCE=1: 894 of 5,773 channel cells lowered (mean 0.49 m, max 4.84 m, cap 10.0 m), 0 corner steps closed
03:38:23 LF_BUILDING_ROAD_M=2: 82,135 road cells never raised
03:38:23 depressions (4-connected): 7,685 cells carved (mean 0.19 m, max 2.75 m), 62 basins deeper than the cap kept, 0s
03:38:23 LF_BUILDING_ROAD_M=2: 16,258 road cells never raised
03:38:23 LF_BUILDINGS: 132,474 cells raised 10 m from 3,105 of 3,105 outlines (0.97 of the outline area as whole cells; 3,844 cells left open: river / water / notch)
03:38:23 LF_BUILDINGS: 7,378 cells raised 10 m from 190 of 190 outlines (0.95 of the outline area as whole cells; 17 cells left open: river / water / notch)
03:38:23 LF_BUILDING_ROAD_M=2: 12,140 road cells never raised
03:38:23 LF_BUILDING_ROAD_M=2: 76,372 road cells never raised
03:38:23 LF_LOSS=cn: AMC II, mean CN 59.7 (HSG A-D + NLCD impervious)
03:38:23 LF_BUILDINGS: 18,336 cells raised 10 m from 2,692 of 2,692 outlines (0.98 of the outline area as whole cells; 397 cells left open: river / water / notch)
03:38:23 LF_BUILDINGS: 114,999 cells raised 10 m from 2,692 of 2,692 outlines (0.98 of the outline area as whole cells; 2,283 cells left open: river / water / notch)
03:38:24 LF_BUILDING_ROAD_M=2: 249,512 road cells never raised
03:38:24 LF_CHAN_ENFORCE=1: 1,207 of 5,927 channel cells lowered (mean 0.54 m, max 7.1 m, cap 10.0 m), 1 corner steps closed
03:38:24 LF_BUILDINGS: 460,487 cells raised 10 m from 2,692 of 2,692 outlines (0.98 of the outline area as whole cells; 8,678 cells left open: river / water / notch)
03:38:24 LF_BUILDING_ROAD_M=2: 2,586 road cells never raised
03:38:24 LF_BUILDING_ROAD_M=2: 136,598 road cells never raised
03:38:24 LF_BUILDING_ROAD_M=2: 22,627 road cells never raised
03:38:24 LF_BUILDINGS: 1,177 cells raised 10 m from 190 of 190 outlines (0.95 of the outline area as whole cells; 3 cells left open: river / water / notch)
03:38:24 depressions (4-connected): 8,671 cells carved (mean 0.18 m, max 3.67 m), 34 basins deeper than the cap kept, 0s
03:38:24 LF_BUILDING_ROAD_M=2: 52,942 road cells never raised
03:38:24 LF_BUILDINGS: 29,546 cells raised 10 m from 190 of 190 outlines (0.95 of the outline area as whole cells; 59 cells left open: river / water / notch)
03:38:24 LF_BUILDINGS: 31,710 cells raised 10 m from 2,992 of 2,992 outlines (0.96 of the outline area as whole cells; 1,689 cells left open: river / water / notch)
03:38:24 LF_BUILDINGS: 198,268 cells raised 10 m from 2,992 of 2,992 outlines (0.96 of the outline area as whole cells; 10,290 cells left open: river / water / notch)
03:38:24 LF_LOSS=cn: AMC II, mean CN 58.5 (HSG A-D + NLCD impervious)
03:38:24 LF_CHAN_ENFORCE=1: 368 of 2,039 channel cells lowered (mean 0.21 m, max 1.36 m, cap 10.0 m), 0 corner steps closed
03:38:25 LF_BUILDING_ROAD_M=2: 267,206 road cells never raised
03:38:25 LF_BUILDING_ROAD_M=2: 444,132 road cells never raised
03:38:25 LF_CHAN_ENFORCE=1: 890 of 5,124 channel cells lowered (mean 1.29 m, max 4.43 m, cap 10.0 m), 0 corner steps closed
03:38:25 depressions (4-connected): 6,470 cells carved (mean 0.06 m, max 2.25 m), 1 basins deeper than the cap kept, 0s
03:38:25 LF_BUILDINGS: 530,341 cells raised 10 m from 3,105 of 3,105 outlines (0.97 of the outline area as whole cells; 14,819 cells left open: river / water / notch)
03:38:25 LF_BUILDINGS: 794,488 cells raised 10 m from 2,992 of 2,992 outlines (0.96 of the outline area as whole cells; 39,590 cells left open: river / water / notch)
03:38:25 depressions (4-connected): 11,922 cells carved (mean 0.34 m, max 3.85 m), 225 basins deeper than the cap kept, 0s
03:38:25 LF_CHAN_ENFORCE=1: 2,572 of 31,589 channel cells lowered (mean 0.34 m, max 3.03 m, cap 10.0 m), 0 corner steps closed
03:38:25 LF_LOSS=cn: AMC II, mean CN 73.7 (HSG A-D + NLCD impervious)
03:38:25 LF_LOSS=cn: AMC II, mean CN 73.9 (HSG A-D + NLCD impervious)
03:38:25 LF_CHAN_ENFORCE=1: 3,584 of 26,110 channel cells lowered (mean 0.51 m, max 7.18 m, cap 10.0 m), 1 corner steps closed
03:38:26 LF_CHAN_ENFORCE=1: 1,205 of 7,601 channel cells lowered (mean 0.18 m, max 1.32 m, cap 10.0 m), 0 corner steps closed
03:38:26 LF_CHAN_ENFORCE=1: 2,234 of 30,663 channel cells lowered (mean 1.18 m, max 4.42 m, cap 10.0 m), 0 corner steps closed
03:38:28 depressions (4-connected): 42,260 cells carved (mean 0.14 m, max 3.78 m), 27 basins deeper than the cap kept, 2s
03:38:28 depressions (4-connected): 34,446 cells carved (mean 0.13 m, max 2.33 m), 88 basins deeper than the cap kept, 2s
03:38:28 LF_LOSS=cn: AMC II, mean CN 58.5 (HSG A-D + NLCD impervious)
03:38:28 LF_LOSS=cn: AMC II, mean CN 59.7 (HSG A-D + NLCD impervious)
03:38:29 depressions (4-connected): 49,597 cells carved (mean 0.22 m, max 3.85 m), 253 basins deeper than the cap kept, 2s
03:38:29 LF_LOSS=cn: AMC II, mean CN 73.9 (HSG A-D + NLCD impervious)
03:38:29 depressions (4-connected): 49,165 cells carved (mean 0.05 m, max 2.25 m), 2 basins deeper than the cap kept, 3s
03:38:30 LF_LOSS=cn: AMC II, mean CN 73.7 (HSG A-D + NLCD impervious)
03:38:32 LF_CHAN_ENFORCE=1: 7,783 of 99,651 channel cells lowered (mean 0.48 m, max 7.24 m, cap 10.0 m), 1 corner steps closed
03:38:33 LF_CHAN_ENFORCE=1: 4,674 of 120,857 channel cells lowered (mean 1.11 m, max 4.38 m, cap 10.0 m), 0 corner steps closed
03:38:33 LF_CHAN_ENFORCE=1: 5,678 of 123,571 channel cells lowered (mean 0.29 m, max 2.95 m, cap 10.0 m), 0 corner steps closed
03:38:37 LF_CHAN_ENFORCE=1: 2,722 of 29,156 channel cells lowered (mean 0.16 m, max 1.34 m, cap 10.0 m), 0 corner steps closed
03:38:41 depressions (4-connected): 118,103 cells carved (mean 0.12 m, max 3.88 m), 61 basins deeper than the cap kept, 9s
03:38:42 LF_LOSS=cn: AMC II, mean CN 58.5 (HSG A-D + NLCD impervious)
03:38:43 depressions (4-connected): 93,984 cells carved (mean 0.12 m, max 3.56 m), 131 basins deeper than the cap kept, 10s
03:38:43 depressions (4-connected): 133,447 cells carved (mean 0.18 m, max 3.81 m), 240 basins deeper than the cap kept, 10s
03:38:44 LF_LOSS=cn: AMC II, mean CN 59.7 (HSG A-D + NLCD impervious)
03:38:44 LF_LOSS=cn: AMC II, mean CN 73.9 (HSG A-D + NLCD impervious)
03:38:50 depressions (4-connected): 165,463 cells carved (mean 0.04 m, max 2.25 m), 0 basins deeper than the cap kept, 13s
03:38:51 LF_LOSS=cn: AMC II, mean CN 73.7 (HSG A-D + NLCD impervious)
03:40:19 rain: max 67 mm, mean 61 mm over 18 h; missing []
03:40:19 effective rain (CN) mean 20 mm of 61 mm (33%)
03:40:19 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
03:40:19 edges (model DEM): N: nan 0, z 133.4..181.5, median 159.7, >1 m below inner 53 | S: nan 0, z 141.2..223.9, median 175.0, >1 m below inner 8 | W: nan 0, z 140.5..166.6, median 149.6, >1 m below inner 36 | E: nan 0, z 132.9..180.8, median 145.4, >1 m below inner 34
03:40:19 model row 0 every 20th cell: 147.0 147.7 148.1 148.7 152.9 152.4 149.0 151.6 151.8 162.7 153.0 153.0 155.1 157.1 169.8 172.3 161.3 162.7 164.4 167.6 168.2 170.3 170.5 169.8 167.7 167.6 166.0 163.5 158.1 157.2 171.1 160.2 159.2 160.1 162.3 161.9 162.5 162.4 164.7 165.6 163.1 160.6 156.2 164.8 160.2 146.7 144.8 142.8 139.0 151.2 137.4 137.1 147.5 147.5 136.5 136.5 138.5 138.3 137.3 137.1
03:40:19 edge flags: sea N/S/W/E 0/0/0/0, chan 18/0/8/11, water 0/0/105/210, rain total row 0 mean 23 mm vs box 20 mm
03:40:20 Manning n: channel/water 0.035, land mean 0.093
03:40:20 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 19.93 -> 15.54 mm (78% kept); solver infiltration off
03:40:20 LF_INFLOW=file: 2 inflow point sources at [('INW101', 683, 30), ('INW102', 30, 1193)]
03:40:21 LF_INLETS: 131 inlets (131 MassDOT, 0 DPW nodes x 0.587); d 0.15 m, clog 0.5 (HEC-22 sag grate design clogging); grate 0.174 m3/s, curb 0.139 m3/s unclogged; 11.4 m3/s clogged -> 11.37 after the network limit (0 of 0 networks capped) -> 8.77 m3/s on 96 cells
03:40:24 rain: max 51 mm, mean 48 mm over 18 h; missing []
03:40:24 effective rain (CN) mean 6 mm of 48 mm (13%)
03:40:24 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
03:40:24 edges (model DEM): N: nan 0, z 92.0..144.9, median 113.5, >1 m below inner 22 | S: nan 0, z 76.0..127.4, median 82.0, >1 m below inner 10 | W: nan 0, z 98.3..146.6, median 115.3, >1 m below inner 36 | E: nan 0, z 75.7..105.8, median 80.5, >1 m below inner 3
03:40:24 model row 0 every 20th cell: 132.5 133.3 134.0 133.4 130.8 129.4 116.6 113.5 113.4 114.8 115.4 118.8 126.5 127.6 114.1 103.8 104.4 105.6 109.6 110.8 112.5 109.7 95.6 92.0 96.9 94.8
03:40:24 edge flags: sea N/S/W/E 0/0/0/0, chan 9/3/4/5, water 36/78/0/36, rain total row 0 mean 7 mm vs box 6 mm
03:40:24 Manning n: channel/water 0.035, land mean 0.084
03:40:24 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 6.27 -> 3.34 mm (53% kept); solver infiltration off
03:40:24 LF_INFLOW=file: 5 inflow point sources at [('INM101', 349, 12), ('INM102', 12, 176), ('INM103', 401, 12), ('INM104', 12, 313), ('INM105', 12, 496)]
03:40:24 rain: max 115 mm, mean 106 mm over 18 h; missing []
03:40:24 LF_INLETS: 108 inlets (108 MassDOT, 0 DPW nodes x 0.587); d 0.15 m, clog 0.5 (HEC-22 sag grate design clogging); grate 0.174 m3/s, curb 0.139 m3/s unclogged; 9.4 m3/s clogged -> 9.37 after the network limit (0 of 0 networks capped) -> 8.77 m3/s on 100 cells
03:40:25 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
03:40:25 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput | hazard | infilfile inlets.asc
03:40:26 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
03:40:26 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput | hazard | infilfile inlets.asc
03:40:26 effective rain (CN) mean 51 mm of 106 mm (48%)
03:40:26 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
03:40:27 edges (model DEM): N: nan 0, z 133.4..181.4, median 159.7, >1 m below inner 43 | S: nan 0, z 141.1..223.9, median 175.0, >1 m below inner 15 | W: nan 0, z 140.5..166.6, median 149.6, >1 m below inner 30 | E: nan 0, z 132.9..180.9, median 145.4, >1 m below inner 22
03:40:27 model row 0 every 20th cell: 146.9 157.9 147.8 147.8 148.2 148.5 148.7 152.6 152.9 152.8 152.4 151.5 149.1 149.1 151.6 151.7 151.7 162.8 162.8 162.8 152.9 153.4 153.0 163.9 155.1 156.0 157.1 158.1 169.9 171.8 172.3 161.7 161.4 161.4 162.7 173.8 164.3 177.5 167.6 167.9 168.2 179.5 170.2 181.4 170.5 169.6 169.8 168.8 167.8 167.5 167.6 177.9 166.0 165.3 163.5 171.3 158.8 168.5 157.1 171.1 17
03:40:27 edge flags: sea N/S/W/E 0/0/0/0, chan 35/0/15/22, water 0/0/210/420, rain total row 0 mean 60 mm vs box 51 mm
03:40:27 Manning n: channel/water 0.035, land mean 0.093
03:40:28 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 50.85 -> 41.47 mm (82% kept); solver infiltration off
03:40:30 LF_INFLOW=file: 2 inflow point sources at [('INW101', 1372, 60), ('INW102', 60, 2387)]
03:40:31 LF_INLETS: 131 inlets (131 MassDOT, 0 DPW nodes x 0.587); d 0.15 m, clog 0.5 (HEC-22 sag grate design clogging); grate 0.174 m3/s, curb 0.139 m3/s unclogged; 11.4 m3/s clogged -> 11.37 after the network limit (0 of 0 networks capped) -> 8.77 m3/s on 98 cells
03:40:37 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
03:40:37 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput | hazard | infilfile inlets.asc
03:40:49 rain: max 80 mm, mean 77 mm over 18 h; missing []
03:40:49 rain: max 93 mm, mean 85 mm over 18 h; missing []
03:40:49 effective rain (CN) mean 36 mm of 85 mm (42%)
03:40:49 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
03:40:49 edges (model DEM): N: nan 0, z 133.4..181.5, median 159.6, >1 m below inner 58 | S: nan 0, z 141.5..223.8, median 175.1, >1 m below inner 8 | W: nan 0, z 140.5..166.5, median 149.6, >1 m below inner 28 | E: nan 0, z 132.9..180.8, median 145.3, >1 m below inner 40
03:40:49 model row 0 every 20th cell: 147.4 148.4 152.4 151.8 153.2 156.3 172.2 163.5 168.3 169.8 167.4 159.4 160.8 171.5 162.8 164.0 162.9 155.1 146.5 141.8 137.4 147.5 136.6 138.4
03:40:49 edge flags: sea N/S/W/E 0/0/0/0, chan 7/0/3/4, water 0/0/42/84, rain total row 0 mean 42 mm vs box 36 mm
03:40:49 Manning n: channel/water 0.035, land mean 0.093
03:40:49 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 35.91 -> 28.93 mm (81% kept); solver infiltration off
03:40:49 LF_INFLOW=file: 2 inflow point sources at [('INW101', 274, 12), ('INW102', 12, 477)]
03:40:50 LF_INLETS: 131 inlets (131 MassDOT, 0 DPW nodes x 0.587); d 0.15 m, clog 0.5 (HEC-22 sag grate design clogging); grate 0.174 m3/s, curb 0.139 m3/s unclogged; 11.4 m3/s clogged -> 11.37 after the network limit (0 of 0 networks capped) -> 8.77 m3/s on 94 cells
03:40:50 effective rain (CN) mean 16 mm of 77 mm (21%)
03:40:50 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
03:40:50 edges (model DEM): N: nan 0, z 92.1..144.9, median 113.4, >1 m below inner 6 | S: nan 0, z 75.9..127.4, median 82.0, >1 m below inner 1 | W: nan 0, z 98.4..146.8, median 115.1, >1 m below inner 14 | E: nan 0, z 75.7..106.5, median 80.5, >1 m below inner 10
03:40:50 model row 0 every 20th cell: 132.6 132.6 132.8 134.0 134.7 133.7 134.4 135.2 144.9 133.6 133.9 132.3 132.3 132.8 133.2 133.4 131.4 129.9 129.1 129.0 130.4 130.2 129.1 130.0 130.7 129.2 127.5 125.7 122.9 119.8 116.6 114.8 113.9 113.6 113.4 113.5 113.5 113.6 113.3 113.4 113.4 113.4 113.4 113.2 113.7 115.0 114.4 114.6 114.7 115.0 115.4 127.3 117.2 118.0 119.3 118.9 120.4 121.5 123.7 125.5 12
03:40:50 edge flags: sea N/S/W/E 0/0/0/0, chan 15/8/10/9, water 180/390/0/180, rain total row 0 mean 17 mm vs box 16 mm
03:40:51 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
03:40:51 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput | hazard | infilfile inlets.asc
03:40:51 Manning n: channel/water 0.035, land mean 0.084
03:40:52 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 16.35 -> 12.08 mm (74% kept); solver infiltration off
03:40:54 LF_INFLOW=file: 5 inflow point sources at [('INM101', 1747, 60), ('INM102', 60, 883), ('INM103', 2006, 60), ('INM104', 60, 1568), ('INM105', 60, 2482)]
03:40:55 LF_INLETS: 108 inlets (108 MassDOT, 0 DPW nodes x 0.587); d 0.15 m, clog 0.5 (HEC-22 sag grate design clogging); grate 0.174 m3/s, curb 0.139 m3/s unclogged; 9.4 m3/s clogged -> 9.37 after the network limit (0 of 0 networks capped) -> 8.85 m3/s on 101 cells
03:40:55 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
03:40:56 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput | hazard | infilfile inlets.asc
03:41:14 rain: max 57 mm, mean 54 mm over 18 h; missing []
03:41:15 effective rain (CN) mean 8 mm of 54 mm (15%)
03:41:15 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
03:41:15 edges (model DEM): N: nan 0, z 92.1..144.9, median 113.4, >1 m below inner 15 | S: nan 0, z 75.9..127.4, median 82.0, >1 m below inner 1 | W: nan 0, z 98.4..146.8, median 115.2, >1 m below inner 20 | E: nan 0, z 75.7..106.3, median 80.5, >1 m below inner 1
03:41:15 model row 0 every 20th cell: 132.6 132.8 134.7 134.4 144.9 133.9 132.3 133.2 131.3 129.0 130.5 129.3 130.7 127.6 122.6 116.6 113.8 113.4 113.5 113.4 113.4 113.4 113.8 114.4 114.7 115.4 117.2 119.3 120.3 123.7 126.5 129.7 130.7 126.3 122.0 114.6 108.3 104.7 102.2 101.0 104.6 106.2 106.1 106.2 109.4 109.6 109.9 110.6 111.0 112.4 112.5 111.8 112.6 101.7 96.7 96.0 94.7 93.1 92.4 94.7 97.0 94.
03:41:15 edge flags: sea N/S/W/E 0/0/0/0, chan 9/5/5/5, water 90/195/0/90, rain total row 0 mean 9 mm vs box 8 mm
03:41:15 Manning n: channel/water 0.035, land mean 0.084
03:41:15 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 8.19 -> 5.31 mm (65% kept); solver infiltration off
03:41:16 LF_INFLOW=file: 5 inflow point sources at [('INM101', 874, 30), ('INM102', 30, 442), ('INM103', 1003, 30), ('INM104', 30, 784), ('INM105', 30, 1241)]
03:41:16 LF_INLETS: 108 inlets (108 MassDOT, 0 DPW nodes x 0.587); d 0.15 m, clog 0.5 (HEC-22 sag grate design clogging); grate 0.174 m3/s, curb 0.139 m3/s unclogged; 9.4 m3/s clogged -> 9.37 after the network limit (0 of 0 networks capped) -> 8.85 m3/s on 101 cells
03:41:17 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
03:41:17 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput | hazard | infilfile inlets.asc
03:41:33 rain: max 225 mm, mean 211 mm over 36 h; missing []
03:41:33 effective rain (CN) mean 97 mm of 211 mm (46%)
03:41:33 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 36}
03:41:33 edges (model DEM): N: nan 0, z 118.8..195.8, median 140.8, >1 m below inner 21 | S: nan 0, z 108.8..230.1, median 148.2, >1 m below inner 18 | W: nan 0, z 157.2..230.1, median 198.7, >1 m below inner 20 | E: nan 0, z 98.1..135.4, median 118.4, >1 m below inner 65
03:41:33 model row 0 every 20th cell: 195.8 189.4 164.0 141.5 136.9 140.9 145.4 145.5 147.2 151.1 142.0 148.3 159.2 145.8 139.0 135.2 132.9 131.6 128.9 127.7 123.5 122.0 120.0 119.0
03:41:33 edge flags: sea N/S/W/E 0/0/0/0, chan 2/5/3/13, water 0/0/60/36, rain total row 0 mean 92 mm vs box 97 mm
03:41:34 Manning n: channel/water 0.035, land mean 0.084
03:41:34 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 96.97 -> 85.81 mm (88% kept); solver infiltration off
03:41:34 LF_INFLOW=file: 4 inflow point sources at [('INL101', 208, 467), ('INL102', 12, 81), ('INL103', 184, 12), ('INL104', 467, 323)]
03:41:34 LF_INLETS: 1,988 inlets (81 MassDOT, 1,907 DPW nodes x 0.587); d 0.15 m, clog 0.5 (HEC-22 sag grate design clogging); grate 0.174 m3/s, curb 0.139 m3/s unclogged; 104.2 m3/s clogged -> 65.63 after the network limit (97 of 218 networks capped) -> 60.8 m3/s on 1,695 cells
03:41:39 rain: max 129 mm, mean 117 mm over 36 h; missing []
03:41:40 effective rain (CN) mean 57 mm of 117 mm (48%)
03:41:40 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 36}
03:41:40 edges (model DEM): N: nan 0, z 185.7..320.0, median 262.3, >1 m below inner 1 | S: nan 0, z 194.1..321.2, median 259.3, >1 m below inner 0 | W: nan 0, z 228.2..275.6, median 237.4, >1 m below inner 0 | E: nan 0, z 177.4..224.0, median 193.7, >1 m below inner 5
03:41:40 model row 0 every 20th cell: 255.6 254.9 254.5 252.3 251.6 252.4 252.0 252.1 253.9 256.7 257.7 260.0 261.6 262.5 262.2 261.8 261.8 261.7 262.0 262.4 262.9 262.8 262.9 262.9 263.7 266.1 270.8 274.6 276.2 277.3 278.0 278.6 279.2 279.1 279.3 279.2 278.2 275.5 273.9 274.1 274.9 274.6 274.6 274.2 274.5 274.6 280.5 285.3 299.0 309.1 319.3 319.0 317.0 314.7 310.9 307.5 299.5 285.0 271.2 263.8 25
03:41:40 edge flags: sea N/S/W/E 0/0/0/0, chan 0/2/3/4, water 0/75/75/0, rain total row 0 mean 63 mm vs box 57 mm
03:41:41 Manning n: channel/water 0.035, land mean 0.092
03:41:41 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 56.63 -> 45.1 mm (80% kept); solver infiltration off
03:41:43 LF_INLETS: 50 inlets (0 MassDOT, 50 DPW nodes x 0.587); d 0.15 m, clog 0.5 (HEC-22 sag grate design clogging); grate 0.174 m3/s, curb 0.139 m3/s unclogged; 2.5 m3/s clogged -> 2.5 after the network limit (2 of 24 networks capped) -> 2.34 m3/s on 45 cells
03:41:47 rain: max 89 mm, mean 76 mm over 36 h; missing []
03:41:48 effective rain (CN) mean 16 mm of 76 mm (21%)
03:41:48 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 36}
03:41:48 edges (model DEM): N: nan 0, z 118.7..201.4, median 140.8, >1 m below inner 28 | S: nan 0, z 108.6..230.5, median 148.7, >1 m below inner 23 | W: nan 0, z 157.1..230.5, median 198.6, >1 m below inner 6 | E: nan 0, z 98.0..135.5, median 118.2, >1 m below inner 67
03:41:48 model row 0 every 20th cell: 196.1 201.4 181.5 176.3 174.4 164.3 151.9 143.0 139.8 137.8 137.2 136.5 137.3 143.6 145.5 145.1 144.5 144.9 145.9 147.8 147.2 147.1 149.3 149.5 148.3 142.0 140.8 143.5 149.6 152.0 159.3 147.3 146.8 145.0 141.9 139.1 148.1 134.9 135.2 133.7 132.9 131.9 131.6 131.5 131.6 129.0 128.8 128.9 136.9 124.5 123.5 133.7 122.7 121.6 120.9 120.0 119.3 118.8 119.1 119.1
03:41:48 edge flags: sea N/S/W/E 0/0/0/0, chan 5/6/5/31, water 0/0/150/90, rain total row 0 mean 12 mm vs box 16 mm
03:41:48 Manning n: channel/water 0.035, land mean 0.084
03:41:48 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 15.64 -> 7.78 mm (50% kept); solver infiltration off
03:41:49 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
03:41:49 LF_INFLOW=file: 4 inflow point sources at [('INL101', 519, 1169), ('INL102', 30, 203), ('INL103', 461, 30), ('INL104', 1169, 809)]
03:41:49 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 129600 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput | hazard | infilfile inlets.asc
03:41:50 rain: max 164 mm, mean 137 mm over 36 h; missing []
03:41:50 LF_INLETS: 1,988 inlets (81 MassDOT, 1,907 DPW nodes x 0.587); d 0.15 m, clog 0.5 (HEC-22 sag grate design clogging); grate 0.174 m3/s, curb 0.139 m3/s unclogged; 104.2 m3/s clogged -> 68.98 after the network limit (95 of 218 networks capped) -> 64.91 m3/s on 1,855 cells
03:41:50 effective rain (CN) mean 73 mm of 137 mm (53%)
03:41:50 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 36}
03:41:50 edges (model DEM): N: nan 0, z 185.8..319.8, median 262.3, >1 m below inner 15 | S: nan 0, z 194.2..321.2, median 259.3, >1 m below inner 29 | W: nan 0, z 228.2..275.7, median 237.3, >1 m below inner 27 | E: nan 0, z 177.5..223.9, median 193.9, >1 m below inner 22
03:41:50 model row 0 every 20th cell: 255.5 253.1 252.3 253.0 257.8 262.2 261.9 261.8 262.9 263.0 266.5 275.4 278.0 279.4 279.1 274.4 274.8 274.3 274.6 291.2 319.2 315.2 307.5 277.2 251.6 240.0 232.7 234.4 261.8 257.3 243.1 225.1 213.6 197.6
03:41:50 edge flags: sea N/S/W/E 0/0/0/0, chan 0/1/2/4, water 0/30/30/0, rain total row 0 mean 87 mm vs box 73 mm
03:41:50 Manning n: channel/water 0.035, land mean 0.092
03:41:50 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 72.51 -> 61.25 mm (84% kept); solver infiltration off
03:41:51 LF_INLETS: 50 inlets (0 MassDOT, 50 DPW nodes x 0.587); d 0.15 m, clog 0.5 (HEC-22 sag grate design clogging); grate 0.174 m3/s, curb 0.139 m3/s unclogged; 2.5 m3/s clogged -> 2.49 after the network limit (2 of 24 networks capped) -> 2.33 m3/s on 43 cells
03:41:56 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
03:41:56 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 129600 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput | hazard | infilfile inlets.asc
03:41:57 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
03:41:57 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 129600 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput | hazard | infilfile inlets.asc
03:42:00 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
03:42:00 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 129600 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput | hazard | infilfile inlets.asc
03:42:01 rain: max 131 mm, mean 120 mm over 36 h; missing []
03:42:05 effective rain (CN) mean 37 mm of 120 mm (31%)
03:42:05 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 36}
03:42:05 edges (model DEM): N: nan 0, z 118.7..201.5, median 140.9, >1 m below inner 31 | S: nan 0, z 108.6..230.6, median 148.7, >1 m below inner 15 | W: nan 0, z 157.1..230.6, median 198.6, >1 m below inner 8 | E: nan 0, z 97.9..135.5, median 118.1, >1 m below inner 18
03:42:05 model row 0 every 20th cell: 196.2 192.0 201.5 187.7 181.6 189.5 176.4 176.2 174.4 169.3 164.3 159.1 151.9 145.5 143.0 152.8 140.0 138.2 137.9 137.8 137.3 136.3 136.4 136.1 137.3 140.1 143.5 144.7 145.5 145.2 145.0 144.6 144.4 145.2 144.9 145.7 145.9 147.5 147.7 147.7 147.1 145.4 147.1 147.1 149.2 151.0 149.5 160.3 148.3 148.7 142.0 141.3 140.7 141.5 143.5 148.2 149.6 162.3 152.1 149.9 15
03:42:05 edge flags: sea N/S/W/E 0/0/0/0, chan 10/9/11/62, water 0/0/300/180, rain total row 0 mean 33 mm vs box 37 mm
03:42:06 Manning n: channel/water 0.035, land mean 0.084
03:42:07 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 37.19 -> 28.92 mm (78% kept); solver infiltration off
03:42:11 LF_INFLOW=file: 4 inflow point sources at [('INL101', 1039, 2339), ('INL102', 60, 407), ('INL103', 923, 60), ('INL104', 2339, 1618)]
03:42:12 LF_INLETS: 1,988 inlets (81 MassDOT, 1,907 DPW nodes x 0.587); d 0.15 m, clog 0.5 (HEC-22 sag grate design clogging); grate 0.174 m3/s, curb 0.139 m3/s unclogged; 104.2 m3/s clogged -> 69.55 after the network limit (89 of 218 networks capped) -> 65.46 m3/s on 1,878 cells
03:42:13 LISFLOOD-FP run 108s
03:42:13 ng command line.
Reading command line done.


Start Date: 9/12/2026 
Start Time: 3:40:25 

Loading DEM520x480
BL corner	(196200.000000,898000.000000)
NODATA_value	-9999.000000
Done.

Loading startfile Done.

Loading boundary condition IDs
FREE on N side start 196200.000000 end 198800.000000
FREE on S side start 196200.000000 end 198800.000000
FREE on W side start 898000.000000 end 900400.000000
FREE on E side start 898000.000000 end 900400.000000
QVAR at point [196262.500000,898652.500000] (12,349) INM101
QVAR at point [197082.500000,900337.500000] (176,12) INM102
QVAR at point [196262.500000,898392.500000] (12,401) INM103
QVAR at point [197767.500000,900337.500000] (313,12) INM104
QVAR at point [198682.500000,900337.500000] (496,12) INM105
Done.

Loading time varying boundary conditions
bdy INM101 read.
bdy INM102 read.
bdy INM103 read.
bdy INM104 read.
bdy INM105 read.
Done.

Loading floodplain Manning's n dataDone.

Loading distributed infiltration dataDone.

Porosity off
Floodplain infiltration set at: 0.0000000000 ms-1


Starting time steps: acceleration mode

loop time 108.000000
Finished.


Finish Date: 9/12/2026 
Finish Time: 3:42:13 


  Total computation time: 1.80 mins


03:42:15 peak wet (hmax >= 10 cm, land) 0.0 km2; largest snapshot wet area 0.0 km2; 37 snapshots
03:42:16 fluxes: 37 snapshots read in 1s; gauge peak flow 
03:42:17 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
03:42:18 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 129600 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput | hazard | infilfile inlets.asc
03:42:18 velocity ({'snapshots': 37, 'vmax_source': 'maxVc (every time step)', 'dv_source': 'max(snapshot h x speed, maxVc x maxVcd)'}): peak speed on wet land p50/p95/max 0.12/2.75/40.81 m/s, peak dv max 1.26 m2/s, 2s
```

## tail $LF_WORK/run_aug2023b_proto_fg_M1_2m_bi/out/w9_log.txt

```
$ tail -n 400 /home/mgeldokla/scratch/lisflood/run_aug2023b_proto_fg_M1_2m_bi/out/w9_log.txt
03:38:26 LF_CHAN_ENFORCE=1: 2,234 of 30,663 channel cells lowered (mean 1.18 m, max 4.42 m, cap 10.0 m), 0 corner steps closed
03:38:28 depressions (4-connected): 42,260 cells carved (mean 0.14 m, max 3.78 m), 27 basins deeper than the cap kept, 2s
03:38:28 depressions (4-connected): 34,446 cells carved (mean 0.13 m, max 2.33 m), 88 basins deeper than the cap kept, 2s
03:38:28 LF_LOSS=cn: AMC II, mean CN 58.5 (HSG A-D + NLCD impervious)
03:38:28 LF_LOSS=cn: AMC II, mean CN 59.7 (HSG A-D + NLCD impervious)
03:38:29 depressions (4-connected): 49,597 cells carved (mean 0.22 m, max 3.85 m), 253 basins deeper than the cap kept, 2s
03:38:29 LF_LOSS=cn: AMC II, mean CN 73.9 (HSG A-D + NLCD impervious)
03:38:29 depressions (4-connected): 49,165 cells carved (mean 0.05 m, max 2.25 m), 2 basins deeper than the cap kept, 3s
03:38:30 LF_LOSS=cn: AMC II, mean CN 73.7 (HSG A-D + NLCD impervious)
03:38:32 LF_CHAN_ENFORCE=1: 7,783 of 99,651 channel cells lowered (mean 0.48 m, max 7.24 m, cap 10.0 m), 1 corner steps closed
03:38:33 LF_CHAN_ENFORCE=1: 4,674 of 120,857 channel cells lowered (mean 1.11 m, max 4.38 m, cap 10.0 m), 0 corner steps closed
03:38:33 LF_CHAN_ENFORCE=1: 5,678 of 123,571 channel cells lowered (mean 0.29 m, max 2.95 m, cap 10.0 m), 0 corner steps closed
03:38:37 LF_CHAN_ENFORCE=1: 2,722 of 29,156 channel cells lowered (mean 0.16 m, max 1.34 m, cap 10.0 m), 0 corner steps closed
03:38:41 depressions (4-connected): 118,103 cells carved (mean 0.12 m, max 3.88 m), 61 basins deeper than the cap kept, 9s
03:38:42 LF_LOSS=cn: AMC II, mean CN 58.5 (HSG A-D + NLCD impervious)
03:38:43 depressions (4-connected): 93,984 cells carved (mean 0.12 m, max 3.56 m), 131 basins deeper than the cap kept, 10s
03:38:43 depressions (4-connected): 133,447 cells carved (mean 0.18 m, max 3.81 m), 240 basins deeper than the cap kept, 10s
03:38:44 LF_LOSS=cn: AMC II, mean CN 59.7 (HSG A-D + NLCD impervious)
03:38:44 LF_LOSS=cn: AMC II, mean CN 73.9 (HSG A-D + NLCD impervious)
03:38:50 depressions (4-connected): 165,463 cells carved (mean 0.04 m, max 2.25 m), 0 basins deeper than the cap kept, 13s
03:38:51 LF_LOSS=cn: AMC II, mean CN 73.7 (HSG A-D + NLCD impervious)
03:40:19 rain: max 67 mm, mean 61 mm over 18 h; missing []
03:40:19 effective rain (CN) mean 20 mm of 61 mm (33%)
03:40:19 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
03:40:19 edges (model DEM): N: nan 0, z 133.4..181.5, median 159.7, >1 m below inner 53 | S: nan 0, z 141.2..223.9, median 175.0, >1 m below inner 8 | W: nan 0, z 140.5..166.6, median 149.6, >1 m below inner 36 | E: nan 0, z 132.9..180.8, median 145.4, >1 m below inner 34
03:40:19 model row 0 every 20th cell: 147.0 147.7 148.1 148.7 152.9 152.4 149.0 151.6 151.8 162.7 153.0 153.0 155.1 157.1 169.8 172.3 161.3 162.7 164.4 167.6 168.2 170.3 170.5 169.8 167.7 167.6 166.0 163.5 158.1 157.2 171.1 160.2 159.2 160.1 162.3 161.9 162.5 162.4 164.7 165.6 163.1 160.6 156.2 164.8 160.2 146.7 144.8 142.8 139.0 151.2 137.4 137.1 147.5 147.5 136.5 136.5 138.5 138.3 137.3 137.1
03:40:19 edge flags: sea N/S/W/E 0/0/0/0, chan 18/0/8/11, water 0/0/105/210, rain total row 0 mean 23 mm vs box 20 mm
03:40:20 Manning n: channel/water 0.035, land mean 0.093
03:40:20 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 19.93 -> 15.54 mm (78% kept); solver infiltration off
03:40:20 LF_INFLOW=file: 2 inflow point sources at [('INW101', 683, 30), ('INW102', 30, 1193)]
03:40:21 LF_INLETS: 131 inlets (131 MassDOT, 0 DPW nodes x 0.587); d 0.15 m, clog 0.5 (HEC-22 sag grate design clogging); grate 0.174 m3/s, curb 0.139 m3/s unclogged; 11.4 m3/s clogged -> 11.37 after the network limit (0 of 0 networks capped) -> 8.77 m3/s on 96 cells
03:40:24 rain: max 51 mm, mean 48 mm over 18 h; missing []
03:40:24 effective rain (CN) mean 6 mm of 48 mm (13%)
03:40:24 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
03:40:24 edges (model DEM): N: nan 0, z 92.0..144.9, median 113.5, >1 m below inner 22 | S: nan 0, z 76.0..127.4, median 82.0, >1 m below inner 10 | W: nan 0, z 98.3..146.6, median 115.3, >1 m below inner 36 | E: nan 0, z 75.7..105.8, median 80.5, >1 m below inner 3
03:40:24 model row 0 every 20th cell: 132.5 133.3 134.0 133.4 130.8 129.4 116.6 113.5 113.4 114.8 115.4 118.8 126.5 127.6 114.1 103.8 104.4 105.6 109.6 110.8 112.5 109.7 95.6 92.0 96.9 94.8
03:40:24 edge flags: sea N/S/W/E 0/0/0/0, chan 9/3/4/5, water 36/78/0/36, rain total row 0 mean 7 mm vs box 6 mm
03:40:24 Manning n: channel/water 0.035, land mean 0.084
03:40:24 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 6.27 -> 3.34 mm (53% kept); solver infiltration off
03:40:24 LF_INFLOW=file: 5 inflow point sources at [('INM101', 349, 12), ('INM102', 12, 176), ('INM103', 401, 12), ('INM104', 12, 313), ('INM105', 12, 496)]
03:40:24 rain: max 115 mm, mean 106 mm over 18 h; missing []
03:40:24 LF_INLETS: 108 inlets (108 MassDOT, 0 DPW nodes x 0.587); d 0.15 m, clog 0.5 (HEC-22 sag grate design clogging); grate 0.174 m3/s, curb 0.139 m3/s unclogged; 9.4 m3/s clogged -> 9.37 after the network limit (0 of 0 networks capped) -> 8.77 m3/s on 100 cells
03:40:25 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
03:40:25 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput | hazard | infilfile inlets.asc
03:40:26 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
03:40:26 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput | hazard | infilfile inlets.asc
03:40:26 effective rain (CN) mean 51 mm of 106 mm (48%)
03:40:26 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
03:40:27 edges (model DEM): N: nan 0, z 133.4..181.4, median 159.7, >1 m below inner 43 | S: nan 0, z 141.1..223.9, median 175.0, >1 m below inner 15 | W: nan 0, z 140.5..166.6, median 149.6, >1 m below inner 30 | E: nan 0, z 132.9..180.9, median 145.4, >1 m below inner 22
03:40:27 model row 0 every 20th cell: 146.9 157.9 147.8 147.8 148.2 148.5 148.7 152.6 152.9 152.8 152.4 151.5 149.1 149.1 151.6 151.7 151.7 162.8 162.8 162.8 152.9 153.4 153.0 163.9 155.1 156.0 157.1 158.1 169.9 171.8 172.3 161.7 161.4 161.4 162.7 173.8 164.3 177.5 167.6 167.9 168.2 179.5 170.2 181.4 170.5 169.6 169.8 168.8 167.8 167.5 167.6 177.9 166.0 165.3 163.5 171.3 158.8 168.5 157.1 171.1 17
03:40:27 edge flags: sea N/S/W/E 0/0/0/0, chan 35/0/15/22, water 0/0/210/420, rain total row 0 mean 60 mm vs box 51 mm
03:40:27 Manning n: channel/water 0.035, land mean 0.093
03:40:28 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 50.85 -> 41.47 mm (82% kept); solver infiltration off
03:40:30 LF_INFLOW=file: 2 inflow point sources at [('INW101', 1372, 60), ('INW102', 60, 2387)]
03:40:31 LF_INLETS: 131 inlets (131 MassDOT, 0 DPW nodes x 0.587); d 0.15 m, clog 0.5 (HEC-22 sag grate design clogging); grate 0.174 m3/s, curb 0.139 m3/s unclogged; 11.4 m3/s clogged -> 11.37 after the network limit (0 of 0 networks capped) -> 8.77 m3/s on 98 cells
03:40:37 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
03:40:37 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput | hazard | infilfile inlets.asc
03:40:49 rain: max 80 mm, mean 77 mm over 18 h; missing []
03:40:49 rain: max 93 mm, mean 85 mm over 18 h; missing []
03:40:49 effective rain (CN) mean 36 mm of 85 mm (42%)
03:40:49 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
03:40:49 edges (model DEM): N: nan 0, z 133.4..181.5, median 159.6, >1 m below inner 58 | S: nan 0, z 141.5..223.8, median 175.1, >1 m below inner 8 | W: nan 0, z 140.5..166.5, median 149.6, >1 m below inner 28 | E: nan 0, z 132.9..180.8, median 145.3, >1 m below inner 40
03:40:49 model row 0 every 20th cell: 147.4 148.4 152.4 151.8 153.2 156.3 172.2 163.5 168.3 169.8 167.4 159.4 160.8 171.5 162.8 164.0 162.9 155.1 146.5 141.8 137.4 147.5 136.6 138.4
03:40:49 edge flags: sea N/S/W/E 0/0/0/0, chan 7/0/3/4, water 0/0/42/84, rain total row 0 mean 42 mm vs box 36 mm
03:40:49 Manning n: channel/water 0.035, land mean 0.093
03:40:49 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 35.91 -> 28.93 mm (81% kept); solver infiltration off
03:40:49 LF_INFLOW=file: 2 inflow point sources at [('INW101', 274, 12), ('INW102', 12, 477)]
03:40:50 LF_INLETS: 131 inlets (131 MassDOT, 0 DPW nodes x 0.587); d 0.15 m, clog 0.5 (HEC-22 sag grate design clogging); grate 0.174 m3/s, curb 0.139 m3/s unclogged; 11.4 m3/s clogged -> 11.37 after the network limit (0 of 0 networks capped) -> 8.77 m3/s on 94 cells
03:40:50 effective rain (CN) mean 16 mm of 77 mm (21%)
03:40:50 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
03:40:50 edges (model DEM): N: nan 0, z 92.1..144.9, median 113.4, >1 m below inner 6 | S: nan 0, z 75.9..127.4, median 82.0, >1 m below inner 1 | W: nan 0, z 98.4..146.8, median 115.1, >1 m below inner 14 | E: nan 0, z 75.7..106.5, median 80.5, >1 m below inner 10
03:40:50 model row 0 every 20th cell: 132.6 132.6 132.8 134.0 134.7 133.7 134.4 135.2 144.9 133.6 133.9 132.3 132.3 132.8 133.2 133.4 131.4 129.9 129.1 129.0 130.4 130.2 129.1 130.0 130.7 129.2 127.5 125.7 122.9 119.8 116.6 114.8 113.9 113.6 113.4 113.5 113.5 113.6 113.3 113.4 113.4 113.4 113.4 113.2 113.7 115.0 114.4 114.6 114.7 115.0 115.4 127.3 117.2 118.0 119.3 118.9 120.4 121.5 123.7 125.5 12
03:40:50 edge flags: sea N/S/W/E 0/0/0/0, chan 15/8/10/9, water 180/390/0/180, rain total row 0 mean 17 mm vs box 16 mm
03:40:51 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
03:40:51 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput | hazard | infilfile inlets.asc
03:40:51 Manning n: channel/water 0.035, land mean 0.084
03:40:52 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 16.35 -> 12.08 mm (74% kept); solver infiltration off
03:40:54 LF_INFLOW=file: 5 inflow point sources at [('INM101', 1747, 60), ('INM102', 60, 883), ('INM103', 2006, 60), ('INM104', 60, 1568), ('INM105', 60, 2482)]
03:40:55 LF_INLETS: 108 inlets (108 MassDOT, 0 DPW nodes x 0.587); d 0.15 m, clog 0.5 (HEC-22 sag grate design clogging); grate 0.174 m3/s, curb 0.139 m3/s unclogged; 9.4 m3/s clogged -> 9.37 after the network limit (0 of 0 networks capped) -> 8.85 m3/s on 101 cells
03:40:55 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
03:40:56 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput | hazard | infilfile inlets.asc
03:41:14 rain: max 57 mm, mean 54 mm over 18 h; missing []
03:41:15 effective rain (CN) mean 8 mm of 54 mm (15%)
03:41:15 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
03:41:15 edges (model DEM): N: nan 0, z 92.1..144.9, median 113.4, >1 m below inner 15 | S: nan 0, z 75.9..127.4, median 82.0, >1 m below inner 1 | W: nan 0, z 98.4..146.8, median 115.2, >1 m below inner 20 | E: nan 0, z 75.7..106.3, median 80.5, >1 m below inner 1
03:41:15 model row 0 every 20th cell: 132.6 132.8 134.7 134.4 144.9 133.9 132.3 133.2 131.3 129.0 130.5 129.3 130.7 127.6 122.6 116.6 113.8 113.4 113.5 113.4 113.4 113.4 113.8 114.4 114.7 115.4 117.2 119.3 120.3 123.7 126.5 129.7 130.7 126.3 122.0 114.6 108.3 104.7 102.2 101.0 104.6 106.2 106.1 106.2 109.4 109.6 109.9 110.6 111.0 112.4 112.5 111.8 112.6 101.7 96.7 96.0 94.7 93.1 92.4 94.7 97.0 94.
03:41:15 edge flags: sea N/S/W/E 0/0/0/0, chan 9/5/5/5, water 90/195/0/90, rain total row 0 mean 9 mm vs box 8 mm
03:41:15 Manning n: channel/water 0.035, land mean 0.084
03:41:15 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 8.19 -> 5.31 mm (65% kept); solver infiltration off
03:41:16 LF_INFLOW=file: 5 inflow point sources at [('INM101', 874, 30), ('INM102', 30, 442), ('INM103', 1003, 30), ('INM104', 30, 784), ('INM105', 30, 1241)]
03:41:16 LF_INLETS: 108 inlets (108 MassDOT, 0 DPW nodes x 0.587); d 0.15 m, clog 0.5 (HEC-22 sag grate design clogging); grate 0.174 m3/s, curb 0.139 m3/s unclogged; 9.4 m3/s clogged -> 9.37 after the network limit (0 of 0 networks capped) -> 8.85 m3/s on 101 cells
03:41:17 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
03:41:17 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput | hazard | infilfile inlets.asc
03:41:33 rain: max 225 mm, mean 211 mm over 36 h; missing []
03:41:33 effective rain (CN) mean 97 mm of 211 mm (46%)
03:41:33 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 36}
03:41:33 edges (model DEM): N: nan 0, z 118.8..195.8, median 140.8, >1 m below inner 21 | S: nan 0, z 108.8..230.1, median 148.2, >1 m below inner 18 | W: nan 0, z 157.2..230.1, median 198.7, >1 m below inner 20 | E: nan 0, z 98.1..135.4, median 118.4, >1 m below inner 65
03:41:33 model row 0 every 20th cell: 195.8 189.4 164.0 141.5 136.9 140.9 145.4 145.5 147.2 151.1 142.0 148.3 159.2 145.8 139.0 135.2 132.9 131.6 128.9 127.7 123.5 122.0 120.0 119.0
03:41:33 edge flags: sea N/S/W/E 0/0/0/0, chan 2/5/3/13, water 0/0/60/36, rain total row 0 mean 92 mm vs box 97 mm
03:41:34 Manning n: channel/water 0.035, land mean 0.084
03:41:34 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 96.97 -> 85.81 mm (88% kept); solver infiltration off
03:41:34 LF_INFLOW=file: 4 inflow point sources at [('INL101', 208, 467), ('INL102', 12, 81), ('INL103', 184, 12), ('INL104', 467, 323)]
03:41:34 LF_INLETS: 1,988 inlets (81 MassDOT, 1,907 DPW nodes x 0.587); d 0.15 m, clog 0.5 (HEC-22 sag grate design clogging); grate 0.174 m3/s, curb 0.139 m3/s unclogged; 104.2 m3/s clogged -> 65.63 after the network limit (97 of 218 networks capped) -> 60.8 m3/s on 1,695 cells
03:41:39 rain: max 129 mm, mean 117 mm over 36 h; missing []
03:41:40 effective rain (CN) mean 57 mm of 117 mm (48%)
03:41:40 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 36}
03:41:40 edges (model DEM): N: nan 0, z 185.7..320.0, median 262.3, >1 m below inner 1 | S: nan 0, z 194.1..321.2, median 259.3, >1 m below inner 0 | W: nan 0, z 228.2..275.6, median 237.4, >1 m below inner 0 | E: nan 0, z 177.4..224.0, median 193.7, >1 m below inner 5
03:41:40 model row 0 every 20th cell: 255.6 254.9 254.5 252.3 251.6 252.4 252.0 252.1 253.9 256.7 257.7 260.0 261.6 262.5 262.2 261.8 261.8 261.7 262.0 262.4 262.9 262.8 262.9 262.9 263.7 266.1 270.8 274.6 276.2 277.3 278.0 278.6 279.2 279.1 279.3 279.2 278.2 275.5 273.9 274.1 274.9 274.6 274.6 274.2 274.5 274.6 280.5 285.3 299.0 309.1 319.3 319.0 317.0 314.7 310.9 307.5 299.5 285.0 271.2 263.8 25
03:41:40 edge flags: sea N/S/W/E 0/0/0/0, chan 0/2/3/4, water 0/75/75/0, rain total row 0 mean 63 mm vs box 57 mm
03:41:41 Manning n: channel/water 0.035, land mean 0.092
03:41:41 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 56.63 -> 45.1 mm (80% kept); solver infiltration off
03:41:43 LF_INLETS: 50 inlets (0 MassDOT, 50 DPW nodes x 0.587); d 0.15 m, clog 0.5 (HEC-22 sag grate design clogging); grate 0.174 m3/s, curb 0.139 m3/s unclogged; 2.5 m3/s clogged -> 2.5 after the network limit (2 of 24 networks capped) -> 2.34 m3/s on 45 cells
03:41:47 rain: max 89 mm, mean 76 mm over 36 h; missing []
03:41:48 effective rain (CN) mean 16 mm of 76 mm (21%)
03:41:48 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 36}
03:41:48 edges (model DEM): N: nan 0, z 118.7..201.4, median 140.8, >1 m below inner 28 | S: nan 0, z 108.6..230.5, median 148.7, >1 m below inner 23 | W: nan 0, z 157.1..230.5, median 198.6, >1 m below inner 6 | E: nan 0, z 98.0..135.5, median 118.2, >1 m below inner 67
03:41:48 model row 0 every 20th cell: 196.1 201.4 181.5 176.3 174.4 164.3 151.9 143.0 139.8 137.8 137.2 136.5 137.3 143.6 145.5 145.1 144.5 144.9 145.9 147.8 147.2 147.1 149.3 149.5 148.3 142.0 140.8 143.5 149.6 152.0 159.3 147.3 146.8 145.0 141.9 139.1 148.1 134.9 135.2 133.7 132.9 131.9 131.6 131.5 131.6 129.0 128.8 128.9 136.9 124.5 123.5 133.7 122.7 121.6 120.9 120.0 119.3 118.8 119.1 119.1
03:41:48 edge flags: sea N/S/W/E 0/0/0/0, chan 5/6/5/31, water 0/0/150/90, rain total row 0 mean 12 mm vs box 16 mm
03:41:48 Manning n: channel/water 0.035, land mean 0.084
03:41:48 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 15.64 -> 7.78 mm (50% kept); solver infiltration off
03:41:49 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
03:41:49 LF_INFLOW=file: 4 inflow point sources at [('INL101', 519, 1169), ('INL102', 30, 203), ('INL103', 461, 30), ('INL104', 1169, 809)]
03:41:49 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 129600 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput | hazard | infilfile inlets.asc
03:41:50 rain: max 164 mm, mean 137 mm over 36 h; missing []
03:41:50 LF_INLETS: 1,988 inlets (81 MassDOT, 1,907 DPW nodes x 0.587); d 0.15 m, clog 0.5 (HEC-22 sag grate design clogging); grate 0.174 m3/s, curb 0.139 m3/s unclogged; 104.2 m3/s clogged -> 68.98 after the network limit (95 of 218 networks capped) -> 64.91 m3/s on 1,855 cells
03:41:50 effective rain (CN) mean 73 mm of 137 mm (53%)
03:41:50 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 36}
03:41:50 edges (model DEM): N: nan 0, z 185.8..319.8, median 262.3, >1 m below inner 15 | S: nan 0, z 194.2..321.2, median 259.3, >1 m below inner 29 | W: nan 0, z 228.2..275.7, median 237.3, >1 m below inner 27 | E: nan 0, z 177.5..223.9, median 193.9, >1 m below inner 22
03:41:50 model row 0 every 20th cell: 255.5 253.1 252.3 253.0 257.8 262.2 261.9 261.8 262.9 263.0 266.5 275.4 278.0 279.4 279.1 274.4 274.8 274.3 274.6 291.2 319.2 315.2 307.5 277.2 251.6 240.0 232.7 234.4 261.8 257.3 243.1 225.1 213.6 197.6
03:41:50 edge flags: sea N/S/W/E 0/0/0/0, chan 0/1/2/4, water 0/30/30/0, rain total row 0 mean 87 mm vs box 73 mm
03:41:50 Manning n: channel/water 0.035, land mean 0.092
03:41:50 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 72.51 -> 61.25 mm (84% kept); solver infiltration off
03:41:51 LF_INLETS: 50 inlets (0 MassDOT, 50 DPW nodes x 0.587); d 0.15 m, clog 0.5 (HEC-22 sag grate design clogging); grate 0.174 m3/s, curb 0.139 m3/s unclogged; 2.5 m3/s clogged -> 2.49 after the network limit (2 of 24 networks capped) -> 2.33 m3/s on 43 cells
03:41:56 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
03:41:56 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 129600 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput | hazard | infilfile inlets.asc
03:41:57 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
03:41:57 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 129600 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput | hazard | infilfile inlets.asc
03:42:00 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
03:42:00 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 129600 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput | hazard | infilfile inlets.asc
03:42:01 rain: max 131 mm, mean 120 mm over 36 h; missing []
03:42:05 effective rain (CN) mean 37 mm of 120 mm (31%)
03:42:05 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 36}
03:42:05 edges (model DEM): N: nan 0, z 118.7..201.5, median 140.9, >1 m below inner 31 | S: nan 0, z 108.6..230.6, median 148.7, >1 m below inner 15 | W: nan 0, z 157.1..230.6, median 198.6, >1 m below inner 8 | E: nan 0, z 97.9..135.5, median 118.1, >1 m below inner 18
03:42:05 model row 0 every 20th cell: 196.2 192.0 201.5 187.7 181.6 189.5 176.4 176.2 174.4 169.3 164.3 159.1 151.9 145.5 143.0 152.8 140.0 138.2 137.9 137.8 137.3 136.3 136.4 136.1 137.3 140.1 143.5 144.7 145.5 145.2 145.0 144.6 144.4 145.2 144.9 145.7 145.9 147.5 147.7 147.7 147.1 145.4 147.1 147.1 149.2 151.0 149.5 160.3 148.3 148.7 142.0 141.3 140.7 141.5 143.5 148.2 149.6 162.3 152.1 149.9 15
03:42:05 edge flags: sea N/S/W/E 0/0/0/0, chan 10/9/11/62, water 0/0/300/180, rain total row 0 mean 33 mm vs box 37 mm
03:42:06 Manning n: channel/water 0.035, land mean 0.084
03:42:07 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 37.19 -> 28.92 mm (78% kept); solver infiltration off
03:42:11 LF_INFLOW=file: 4 inflow point sources at [('INL101', 1039, 2339), ('INL102', 60, 407), ('INL103', 923, 60), ('INL104', 2339, 1618)]
03:42:12 LF_INLETS: 1,988 inlets (81 MassDOT, 1,907 DPW nodes x 0.587); d 0.15 m, clog 0.5 (HEC-22 sag grate design clogging); grate 0.174 m3/s, curb 0.139 m3/s unclogged; 104.2 m3/s clogged -> 69.55 after the network limit (89 of 218 networks capped) -> 65.46 m3/s on 1,878 cells
03:42:13 LISFLOOD-FP run 108s
03:42:13 ng command line.
Reading command line done.


Start Date: 9/12/2026 
Start Time: 3:40:25 

Loading DEM520x480
BL corner	(196200.000000,898000.000000)
NODATA_value	-9999.000000
Done.

Loading startfile Done.

Loading boundary condition IDs
FREE on N side start 196200.000000 end 198800.000000
FREE on S side start 196200.000000 end 198800.000000
FREE on W side start 898000.000000 end 900400.000000
FREE on E side start 898000.000000 end 900400.000000
QVAR at point [196262.500000,898652.500000] (12,349) INM101
QVAR at point [197082.500000,900337.500000] (176,12) INM102
QVAR at point [196262.500000,898392.500000] (12,401) INM103
QVAR at point [197767.500000,900337.500000] (313,12) INM104
QVAR at point [198682.500000,900337.500000] (496,12) INM105
Done.

Loading time varying boundary conditions
bdy INM101 read.
bdy INM102 read.
bdy INM103 read.
bdy INM104 read.
bdy INM105 read.
Done.

Loading floodplain Manning's n dataDone.

Loading distributed infiltration dataDone.

Porosity off
Floodplain infiltration set at: 0.0000000000 ms-1


Starting time steps: acceleration mode

loop time 108.000000
Finished.


Finish Date: 9/12/2026 
Finish Time: 3:42:13 


  Total computation time: 1.80 mins


03:42:15 peak wet (hmax >= 10 cm, land) 0.0 km2; largest snapshot wet area 0.0 km2; 37 snapshots
03:42:16 fluxes: 37 snapshots read in 1s; gauge peak flow 
03:42:17 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
03:42:18 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 129600 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput | hazard | infilfile inlets.asc
03:42:18 velocity ({'snapshots': 37, 'vmax_source': 'maxVc (every time step)', 'dv_source': 'max(snapshot h x speed, maxVc x maxVcd)'}): peak speed on wet land p50/p95/max 0.12/2.75/40.81 m/s, peak dv max 1.26 m2/s, 2s
03:42:19 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_aug2023b_proto_fg_M1_5m_bi/out
03:42:19 rain: max 212 mm, mean 180 mm over 36 h; missing []
03:42:24 effective rain (CN) mean 109 mm of 180 mm (60%)
03:42:24 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 36}
03:42:24 edges (model DEM): N: nan 0, z 185.6..320.1, median 262.3, >1 m below inner 1 | S: nan 0, z 194.1..321.2, median 259.3, >1 m below inner 0 | W: nan 0, z 228.2..275.6, median 237.5, >1 m below inner 0 | E: nan 0, z 177.4..223.9, median 193.7, >1 m below inner 4
03:42:24 model row 0 every 20th cell: 255.6 255.3 254.8 254.8 254.6 253.4 252.3 252.0 251.6 251.7 252.5 252.1 252.0 252.0 252.1 253.1 254.0 255.2 256.7 256.5 257.6 259.2 260.0 260.9 261.5 262.1 262.5 262.5 262.2 262.1 261.8 261.8 261.8 261.8 261.7 261.9 262.0 262.1 262.4 262.8 262.9 262.6 262.8 262.8 262.9 262.9 262.9 263.1 263.7 264.7 266.0 267.8 270.7 273.9 274.5 275.3 276.2 276.9 277.3 277.7 27
03:42:24 edge flags: sea N/S/W/E 0/0/0/0, chan 0/4/4/8, water 0/150/150/0, rain total row 0 mean 126 mm vs box 109 mm
03:42:26 Manning n: channel/water 0.035, land mean 0.092
03:42:27 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 108.5 -> 97.33 mm (90% kept); solver infiltration off
03:42:33 LF_INLETS: 50 inlets (0 MassDOT, 50 DPW nodes x 0.587); d 0.15 m, clog 0.5 (HEC-22 sag grate design clogging); grate 0.174 m3/s, curb 0.139 m3/s unclogged; 2.5 m3/s clogged -> 2.52 after the network limit (2 of 24 networks capped) -> 2.41 m3/s on 48 cells
03:42:44 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
03:42:44 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 129600 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput | hazard | infilfile inlets.asc
03:44:04 LISFLOOD-FP run 193s
03:44:04 cceleration formulation for floodplain flow
manningfile = n.asc
dynamicrainfile = rain.nc
bcifile = run.bci
startfile = start.wd
bdyfile = run.bdy
qoutput
hazard

Hazard mode on
infilfile = inlets.asc
Reading parameters done.

Reading command line.
Reading command line done.


Start Date: 9/12/2026 
Start Time: 3:40:51 

Loading DEM480x480
BL corner	(172800.000000,887000.000000)
NODATA_value	-9999.000000
Done.

Loading startfile Done.

Loading boundary condition IDs
FREE on N side start 172800.000000 end 175200.000000
FREE on S side start 172800.000000 end 175200.000000
FREE on W side start 887000.000000 end 889400.000000
FREE on E side start 887000.000000 end 889400.000000
QVAR at point [172862.500000,888027.500000] (12,274) INW101
QVAR at point [175187.500000,889337.500000] (477,12) INW102
Done.

Loading time varying boundary conditions
bdy INW101 read.
bdy INW102 read.
Done.

Loading floodplain Manning's n dataDone.

Loading distributed infiltration dataDone.

Porosity off
Floodplain infiltration set at: 0.0000000000 ms-1


Starting time steps: acceleration mode

loop time 193.000000
Finished.


Finish Date: 9/12/2026 
Finish Time: 3:44:4 


  Total computation time: 3.22 mins


03:44:06 peak wet (hmax >= 10 cm, land) 0.3 km2; largest snapshot wet area 0.2 km2; 37 snapshots
03:44:08 fluxes: 37 snapshots read in 2s; gauge peak flow 
03:44:10 velocity ({'snapshots': 37, 'vmax_source': 'maxVc (every time step)', 'dv_source': 'max(snapshot h x speed, maxVc x maxVcd)'}): peak speed on wet land p50/p95/max 0.56/18.94/74.32 m/s, peak dv max 12.37 m2/s, 3s
03:44:11 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_aug2021_proto_fg_W1_5m_bi/out
03:55:52 LISFLOOD-FP run 874s
03:55:52 mmand line.
Reading command line done.


Start Date: 9/12/2026 
Start Time: 3:41:17 

Loading DEM1300x1200
BL corner	(196200.000000,898000.000000)
NODATA_value	-9999.000000
Done.

Loading startfile Done.

Loading boundary condition IDs
FREE on N side start 196200.000000 end 198800.000000
FREE on S side start 196200.000000 end 198800.000000
FREE on W side start 898000.000000 end 900400.000000
FREE on E side start 898000.000000 end 900400.000000
QVAR at point [196261.000000,898651.000000] (30,874) INM101
QVAR at point [197085.000000,900339.000000] (442,30) INM102
QVAR at point [196261.000000,898393.000000] (30,1003) INM103
QVAR at point [197769.000000,900339.000000] (784,30) INM104
QVAR at point [198683.000000,900339.000000] (1241,30) INM105
Done.

Loading time varying boundary conditions
bdy INM101 read.
bdy INM102 read.
bdy INM103 read.
bdy INM104 read.
bdy INM105 read.
Done.

Loading floodplain Manning's n dataDone.

Loading distributed infiltration dataDone.

Porosity off
Floodplain infiltration set at: 0.0000000000 ms-1


Starting time steps: acceleration mode

loop time 872.000000
Finished.


Finish Date: 9/12/2026 
Finish Time: 3:55:51 


  Total computation time: 14.55 mins


03:55:57 LF_COMPACT: 2308 snapshot files gzipped, 223.2 GB of disk saved
03:55:57 LISFLOOD-FP run 2120s
03:55:57 000
t=172760.000000	dt=1.000000
t=172761.000000	dt=1.000000
t=172762.000000	dt=1.000000
t=172763.000000	dt=1.000000
t=172764.000000	dt=1.000000
t=172765.000000	dt=1.000000
t=172766.000000	dt=1.000000
t=172767.000000	dt=1.000000
t=172768.000000	dt=1.000000
t=172769.000000	dt=1.000000
t=172770.000000	dt=1.000000
t=172771.000000	dt=1.000000
t=172772.000000	dt=1.000000
t=172773.000000	dt=1.000000
t=172774.000000	dt=1.000000
t=172775.000000	dt=1.000000
t=172776.000000	dt=1.000000
t=172777.000000	dt=1.000000
t=172778.000000	dt=1.000000
t=172779.000000	dt=1.000000
t=172780.000000	dt=1.000000
t=172781.000000	dt=1.000000
t=172782.000000	dt=1.000000
t=172783.000000	dt=1.000000
t=172784.000000	dt=1.000000
t=172785.000000	dt=1.000000
t=172786.000000	dt=1.000000
t=172787.000000	dt=1.000000
t=172788.000000	dt=1.000000
t=172789.000000	dt=1.000000
t=172790.000000	dt=1.000000
t=172791.000000	dt=1.000000
t=172792.000000	dt=1.000000
t=172793.000000	dt=1.000000
t=172794.000000	dt=1.000000
t=172795.000000	dt=1.000000
t=172796.000000	dt=1.000000
t=172797.000000	dt=1.000000
t=172798.000000	dt=1.000000
t=172799.000000	dt=1.000000
Writing snapshot at t=172800.000000
loop time 2093.000000
Writing max files

03:55:57 LF_STAGE=solve: solver done in 2120s, raw results left in /home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120900_m0/results for LF_STAGE=post
03:56:04 peak wet (hmax >= 10 cm, land) 0.1 km2; largest snapshot wet area 0.0 km2; 37 snapshots
03:56:16 fluxes: 37 snapshots read in 12s; gauge peak flow 
03:56:34 w9 LISFLOOD-FP benchmark: forecast_fcd3_forecast_d3_2026120900_m0 box (128000.0, 856000.0, 206000.0, 946000.0) res 20.0 m, 48 h from 2026-12-09T00:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
03:56:34 built /home/mgeldokla/scratch/lisflood/build_cuda/lisflood (CUDA True) in 0s
03:56:34 LF_STAGE=post: probe result from the solve stage, solver not run
03:56:34 elevation: 30 tiles of 10 m
03:56:35 velocity ({'snapshots': 37, 'vmax_source': 'maxVc (every time step)', 'dv_source': 'max(snapshot h x speed, maxVc x maxVcd)'}): peak speed on wet land p50/p95/max 0.10/4.68/108.21 m/s, peak dv max 9.79 m2/s, 19s
```

## tail $LF_WORK/run_aug2023b_proto_fg_M1_1m_bi/out/w9_log.txt

```
$ tail -n 400 /home/mgeldokla/scratch/lisflood/run_aug2023b_proto_fg_M1_1m_bi/out/w9_log.txt
04:08:20 NLCD impervious: 2/2 tiles, mean 12.6% paved
04:08:20 grid 2400 x 2600 = 6.24 M cells at 1 m; sea 0.0%
04:08:20 NLCD impervious: 2/2 tiles, mean 12.6% paved
04:08:20 LF_FINE_CHAN: 36,508 channel cells from M1_flowlines.json (width >= 0.71 x RES)
04:08:20 channels: 36,508 cells burnt, mean 0.34 m (volume-equivalent)
04:08:21 crossings: 18 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 14 notches joined to their outlet (224 cells)
04:08:21 LF_FINE_CHAN: 36,508 channel cells from M1_flowlines.json (width >= 0.71 x RES)
04:08:21 channels: 36,508 cells burnt, mean 0.34 m (volume-equivalent)
04:08:21 crossings: 18 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 14 notches joined to their outlet (224 cells)
04:08:21 LF_FINE_CHAN: 36,508 channel cells from M1_flowlines.json (width >= 0.71 x RES)
04:08:21 channels: 36,508 cells burnt, mean 0.34 m (volume-equivalent)
04:08:21 crossings: 18 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 14 notches joined to their outlet (224 cells)
04:08:23 LF_BUILDING_ROAD_M=2: 249,512 road cells never raised
04:08:23 w9 LISFLOOD-FP benchmark: aug2023b_proto_fg_M1_1m_p2c05blk box (196200.0, 898000.0, 198800.0, 900400.0) res 1.0 m, 18 h from 2023-08-18T05:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
04:08:23 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
04:08:23 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
04:08:23 LF_BUILDING_ROAD_M=2: 249,512 road cells never raised
04:08:23 probe failed, assuming forward / y-ascending / mm: FileExistsError(17, 'File exists')
04:08:23 LF_BUILDINGS: 460,487 cells raised 10 m from 2,692 of 2,692 outlines (0.98 of the outline area as whole cells; 8,678 cells left open: river / water / notch)
04:08:24 w9 LISFLOOD-FP benchmark: aug2023b_proto_fg_M1_1m_p2c10 box (196200.0, 898000.0, 198800.0, 900400.0) res 1.0 m, 18 h from 2023-08-18T05:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
04:08:24 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
04:08:24 probe: {'quadrants': {'NW': 0.05369, 'NE': 0.00894, 'SW': 0.00894, 'SE': 0.00031}, 'flip_y': False, 'flip_x': False, 'scale': 1.0, 'probe_B_ratio': 1.0, 'convention': 'forward'}
04:08:24 LF_BUILDINGS: 460,487 cells raised 10 m from 2,692 of 2,692 outlines (0.98 of the outline area as whole cells; 8,678 cells left open: river / water / notch)
04:08:24 LF_BUILDINGS: 460,487 cells raised 10 m from 2,692 of 2,692 outlines (0.98 of the outline area as whole cells; 8,678 cells left open: river / water / notch)
04:08:24 probe: {'quadrants': {'NW': 0.05369, 'NE': 0.00894, 'SW': 0.00894, 'SE': 0.00031}, 'flip_y': False, 'flip_x': False, 'scale': 1.0, 'probe_B_ratio': 1.0, 'convention': 'forward'}
04:08:24 elevation: 2 tiles of 10 m
04:08:25 elevation: 2 tiles of 10 m
04:08:25 LF_FINE_DEM: M1_1m.npz at 1 m, 2400 x 2600 cells; 10 m layers repeated x10
04:08:25 edges (raw DEM at RES): N: nan 0, z 92.1..135.5, median 113.4, >1 m below inner 0 | S: nan 0, z 76.2..121.5, median 82.0, >1 m below inner 0 | W: nan 0, z 98.4..136.6, median 115.0, >1 m below inner 0 | E: nan 0, z 76.2..106.5, median 80.5, >1 m below inner 0
04:08:25 row 0 (north edge) every 20th cell: 132.6 132.6 132.8 134.0 134.7 133.7 134.4 135.2 134.9 133.6 133.9 132.3 132.3 132.8 133.2 133.4 131.4 129.9 129.1 129.0 130.4 130.2 129.1 130.0 130.7 129.2 127.5 125.7 122.9 119.8 116.6 114.8 113.9 113.6 113.4 113.5 113.5 113.6 113.4 113.4 113.4 113.4 113.4 113.5 113.7 115.0 114.4 114.6 114.7 115.0 115.4 117.2 117.2 118.0 119.3 118.9 120.4 121.5 123.7 1
04:08:25 row 1 every 20th cell: 132.6 132.5 132.7 134.0 134.6 133.7 134.4 135.3 134.9 133.6 134.0 132.4 132.3 132.7 133.2 133.5 131.3 129.9 129.1 129.1 130.6 130.4 129.5 130.3 130.7 129.7 127.9 125.9 122.9 120.0 116.6 114.8 113.8 113.6 113.5 113.5 113.5 113.6 113.4 113.5 113.3 113.4 113.4 113.5 113.3 114.9 114.4 114.6 114.7 114.9 115.4 117.2 117.2 118.0 119.2 118.8 120.2 121.5 123.7 125.6 126.5 12
04:08:25 grid 2400 x 2600 = 6.24 M cells at 1 m; sea 0.0%
04:08:25 elevation: 2 tiles of 10 m
04:08:25 LF_FINE_DEM: M1_1m.npz at 1 m, 2400 x 2600 cells; 10 m layers repeated x10
04:08:25 edges (raw DEM at RES): N: nan 0, z 92.1..135.5, median 113.4, >1 m below inner 0 | S: nan 0, z 76.2..121.5, median 82.0, >1 m below inner 0 | W: nan 0, z 98.4..136.6, median 115.0, >1 m below inner 0 | E: nan 0, z 76.2..106.5, median 80.5, >1 m below inner 0
04:08:25 row 0 (north edge) every 20th cell: 132.6 132.6 132.8 134.0 134.7 133.7 134.4 135.2 134.9 133.6 133.9 132.3 132.3 132.8 133.2 133.4 131.4 129.9 129.1 129.0 130.4 130.2 129.1 130.0 130.7 129.2 127.5 125.7 122.9 119.8 116.6 114.8 113.9 113.6 113.4 113.5 113.5 113.6 113.4 113.4 113.4 113.4 113.4 113.5 113.7 115.0 114.4 114.6 114.7 115.0 115.4 117.2 117.2 118.0 119.3 118.9 120.4 121.5 123.7 1
04:08:25 NLCD impervious: 2/2 tiles, mean 12.6% paved
04:08:25 row 1 every 20th cell: 132.6 132.5 132.7 134.0 134.6 133.7 134.4 135.3 134.9 133.6 134.0 132.4 132.3 132.7 133.2 133.5 131.3 129.9 129.1 129.1 130.6 130.4 129.5 130.3 130.7 129.7 127.9 125.9 122.9 120.0 116.6 114.8 113.8 113.6 113.5 113.5 113.5 113.6 113.4 113.5 113.3 113.4 113.4 113.5 113.3 114.9 114.4 114.6 114.7 114.9 115.4 117.2 117.2 118.0 119.2 118.8 120.2 121.5 123.7 125.6 126.5 12
04:08:25 grid 2400 x 2600 = 6.24 M cells at 1 m; sea 0.0%
04:08:25 NLCD impervious: 2/2 tiles, mean 12.6% paved
04:08:25 LF_FINE_DEM: M1_1m.npz at 1 m, 2400 x 2600 cells; 10 m layers repeated x10
04:08:25 edges (raw DEM at RES): N: nan 0, z 92.1..135.5, median 113.4, >1 m below inner 0 | S: nan 0, z 76.2..121.5, median 82.0, >1 m below inner 0 | W: nan 0, z 98.4..136.6, median 115.0, >1 m below inner 0 | E: nan 0, z 76.2..106.5, median 80.5, >1 m below inner 0
04:08:25 row 0 (north edge) every 20th cell: 132.6 132.6 132.8 134.0 134.7 133.7 134.4 135.2 134.9 133.6 133.9 132.3 132.3 132.8 133.2 133.4 131.4 129.9 129.1 129.0 130.4 130.2 129.1 130.0 130.7 129.2 127.5 125.7 122.9 119.8 116.6 114.8 113.9 113.6 113.4 113.5 113.5 113.6 113.4 113.4 113.4 113.4 113.4 113.5 113.7 115.0 114.4 114.6 114.7 115.0 115.4 117.2 117.2 118.0 119.3 118.9 120.4 121.5 123.7 1
04:08:25 row 1 every 20th cell: 132.6 132.5 132.7 134.0 134.6 133.7 134.4 135.3 134.9 133.6 134.0 132.4 132.3 132.7 133.2 133.5 131.3 129.9 129.1 129.1 130.6 130.4 129.5 130.3 130.7 129.7 127.9 125.9 122.9 120.0 116.6 114.8 113.8 113.6 113.5 113.5 113.5 113.6 113.4 113.5 113.3 113.4 113.4 113.5 113.3 114.9 114.4 114.6 114.7 114.9 115.4 117.2 117.2 118.0 119.2 118.8 120.2 121.5 123.7 125.6 126.5 12
04:08:25 grid 2400 x 2600 = 6.24 M cells at 1 m; sea 0.0%
04:08:26 NLCD impervious: 2/2 tiles, mean 12.6% paved
04:08:26 LF_FINE_CHAN: 36,508 channel cells from M1_flowlines.json (width >= 0.71 x RES)
04:08:26 channels: 36,508 cells burnt, mean 0.34 m (volume-equivalent)
04:08:26 LF_XINGS_PARTIAL=1.0 (ids:u62560,u55932): 2 culvert notches raised; bridges stay open
04:08:26 crossings: 18 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 14 notches joined to their outlet (224 cells)
04:08:26 LF_FINE_CHAN: 36,508 channel cells from M1_flowlines.json (width >= 0.71 x RES)
04:08:26 channels: 36,508 cells burnt, mean 0.34 m (volume-equivalent)
04:08:26 crossings: 18 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 14 notches joined to their outlet (224 cells)
04:08:27 LF_FINE_CHAN: 36,508 channel cells from M1_flowlines.json (width >= 0.71 x RES)
04:08:27 channels: 36,508 cells burnt, mean 0.34 m (volume-equivalent)
04:08:27 crossings: 18 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 14 notches joined to their outlet (224 cells)
04:08:28 LF_BUILDING_ROAD_M=2: 249,512 road cells never raised
04:08:28 LF_BUILDING_ROAD_M=2: 249,512 road cells never raised
04:08:29 LF_BUILDINGS: 460,487 cells raised 10 m from 2,692 of 2,692 outlines (0.98 of the outline area as whole cells; 8,678 cells left open: river / water / notch)
04:08:29 LF_BUILDINGS: 460,487 cells raised 10 m from 2,692 of 2,692 outlines (0.98 of the outline area as whole cells; 8,678 cells left open: river / water / notch)
04:08:29 LF_BUILDING_ROAD_M=2: 249,512 road cells never raised
04:08:29 LF_BUILDINGS: 460,487 cells raised 10 m from 2,692 of 2,692 outlines (0.98 of the outline area as whole cells; 8,678 cells left open: river / water / notch)
04:08:33 LF_CHAN_ENFORCE=1: 7,783 of 99,651 channel cells lowered (mean 0.48 m, max 7.24 m, cap 10.0 m), 1 corner steps closed
04:08:33 LF_CHAN_ENFORCE=1: 7,783 of 99,651 channel cells lowered (mean 0.48 m, max 7.24 m, cap 10.0 m), 1 corner steps closed
04:08:34 LF_CHAN_ENFORCE=1: 7,783 of 99,651 channel cells lowered (mean 0.48 m, max 7.24 m, cap 10.0 m), 1 corner steps closed
04:08:37 LF_CHAN_ENFORCE=1: 7,972 of 99,601 channel cells lowered (mean 0.53 m, max 7.24 m, cap 10.0 m), 1 corner steps closed
04:08:37 LF_CHAN_ENFORCE=1: 7,783 of 99,651 channel cells lowered (mean 0.48 m, max 7.24 m, cap 10.0 m), 1 corner steps closed
04:08:37 LF_CHAN_ENFORCE=1: 7,783 of 99,651 channel cells lowered (mean 0.48 m, max 7.24 m, cap 10.0 m), 1 corner steps closed
04:08:44 depressions (4-connected): 118,103 cells carved (mean 0.12 m, max 3.88 m), 61 basins deeper than the cap kept, 11s
04:08:44 depressions (4-connected): 118,103 cells carved (mean 0.12 m, max 3.88 m), 61 basins deeper than the cap kept, 10s
04:08:44 LF_LOSS=cn: AMC II, mean CN 58.5 (HSG A-D + NLCD impervious)
04:08:44 depressions (4-connected): 118,103 cells carved (mean 0.12 m, max 3.88 m), 61 basins deeper than the cap kept, 11s
04:08:44 LF_LOSS=cn: AMC II, mean CN 58.5 (HSG A-D + NLCD impervious)
04:08:45 LF_LOSS=cn: AMC II, mean CN 58.5 (HSG A-D + NLCD impervious)
04:08:46 depressions (4-connected): 118,536 cells carved (mean 0.12 m, max 3.88 m), 61 basins deeper than the cap kept, 9s
04:08:46 depressions (4-connected): 118,103 cells carved (mean 0.12 m, max 3.88 m), 61 basins deeper than the cap kept, 9s
04:08:47 LF_LOSS=cn: AMC II, mean CN 58.5 (HSG A-D + NLCD impervious)
04:08:47 depressions (4-connected): 118,103 cells carved (mean 0.12 m, max 3.88 m), 61 basins deeper than the cap kept, 9s
04:08:47 LF_LOSS=cn: AMC II, mean CN 58.5 (HSG A-D + NLCD impervious)
04:08:47 LF_LOSS=cn: AMC II, mean CN 58.5 (HSG A-D + NLCD impervious)
04:10:49 rain: max 57 mm, mean 54 mm over 18 h; missing []
04:10:50 effective rain (CN) mean 8 mm of 54 mm (15%)
04:10:50 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
04:10:51 edges (model DEM): N: nan 0, z 92.1..144.9, median 113.4, >1 m below inner 6 | S: nan 0, z 75.9..127.4, median 82.0, >1 m below inner 1 | W: nan 0, z 98.4..146.8, median 115.1, >1 m below inner 14 | E: nan 0, z 75.7..106.5, median 80.5, >1 m below inner 10
04:10:51 model row 0 every 20th cell: 132.6 132.6 132.8 134.0 134.7 133.7 134.4 135.2 144.9 133.6 133.9 132.3 132.3 132.8 133.2 133.4 131.4 129.9 129.1 129.0 130.4 130.2 129.1 130.0 130.7 129.2 127.5 125.7 122.9 119.8 116.6 114.8 113.9 113.6 113.4 113.5 113.5 113.6 113.3 113.4 113.4 113.4 113.4 113.2 113.7 115.0 114.4 114.6 114.7 115.0 115.4 127.3 117.2 118.0 119.3 118.9 120.4 121.5 123.7 125.5 12
04:10:51 edge flags: sea N/S/W/E 0/0/0/0, chan 15/8/10/9, water 180/390/0/180, rain total row 0 mean 9 mm vs box 8 mm
04:10:51 Manning n: channel/water 0.035, land mean 0.084
04:10:52 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 8.19 -> 5.31 mm (65% kept); solver infiltration off
04:10:54 LF_INFLOW=file: 5 inflow point sources at [('INM101', 1747, 60), ('INM102', 60, 883), ('INM103', 2006, 60), ('INM104', 60, 1568), ('INM105', 60, 2482)]
04:10:54 rain: max 57 mm, mean 54 mm over 18 h; missing []
04:10:55 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput
04:10:55 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
04:10:55 LF_DRAINNET_MASSDOT: {"in_box": 108, "status_dropped": 0, "not_inlet": 0, "near_network_cb": 100, "used": 8}
04:10:56 effective rain (CN) mean 8 mm of 54 mm (15%)
04:10:56 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
04:10:56 edges (model DEM): N: nan 0, z 92.1..144.9, median 113.4, >1 m below inner 6 | S: nan 0, z 75.9..127.4, median 82.0, >1 m below inner 1 | W: nan 0, z 98.4..146.8, median 115.1, >1 m below inner 14 | E: nan 0, z 75.7..106.5, median 80.5, >1 m below inner 10
04:10:56 model row 0 every 20th cell: 132.6 132.6 132.8 134.0 134.7 133.7 134.4 135.2 144.9 133.6 133.9 132.3 132.3 132.8 133.2 133.4 131.4 129.9 129.1 129.0 130.4 130.2 129.1 130.0 130.7 129.2 127.5 125.7 122.9 119.8 116.6 114.8 113.9 113.6 113.4 113.5 113.5 113.6 113.3 113.4 113.4 113.4 113.4 113.2 113.7 115.0 114.4 114.6 114.7 115.0 115.4 127.3 117.2 118.0 119.3 118.9 120.4 121.5 123.7 125.5 12
04:10:56 edge flags: sea N/S/W/E 0/0/0/0, chan 15/8/10/9, water 180/390/0/180, rain total row 0 mean 9 mm vs box 8 mm
04:10:57 Manning n: channel/water 0.035, land mean 0.084
04:10:58 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 8.19 -> 5.31 mm (65% kept); solver infiltration off
04:11:00 LF_DRAINNET: inflow series cut per chunk: 5 sources
04:11:00 LF_DRAINNET coupling: {"nodes": 2147, "pipes": 1949, "inlets": 1249, "free_inlets": 8, "inlet_q_m3s": 0.0868, "outlets_mapped": 126, "outlets_dead_end_near_water": 14, "outlets_box_edge": 12, "dead_ends_surcharging": 112, "network": {"pipes": 1949, "dropped_loop_edges": 21, "outlets": 152, "dead_ends": 112, "slope_source": {"filled": 1543, "layer": 391, "floor": 15}, "capacity_m3s_p10_p50
04:11:00 LF_INFLOW=file: 5 inflow point sources at [('INM101', 1747, 60), ('INM102', 60, 883), ('INM103', 2006, 60), ('INM104', 60, 1568), ('INM105', 60, 2482)]
04:11:01 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput
04:11:30 rain: max 57 mm, mean 54 mm over 18 h; missing []
04:11:31 effective rain (CN) mean 8 mm of 54 mm (15%)
04:11:31 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
04:11:31 edges (model DEM): N: nan 0, z 92.1..144.9, median 113.4, >1 m below inner 6 | S: nan 0, z 75.9..127.4, median 82.0, >1 m below inner 1 | W: nan 0, z 98.4..146.8, median 115.1, >1 m below inner 14 | E: nan 0, z 75.7..106.5, median 80.5, >1 m below inner 10
04:11:31 model row 0 every 20th cell: 132.6 132.6 132.8 134.0 134.7 133.7 134.4 135.2 144.9 133.6 133.9 132.3 132.3 132.8 133.2 133.4 131.4 129.9 129.1 129.0 130.4 130.2 129.1 130.0 130.7 129.2 127.5 125.7 122.9 119.8 116.6 114.8 113.9 113.6 113.4 113.5 113.5 113.6 113.3 113.4 113.4 113.4 113.4 113.2 113.7 115.0 114.4 114.6 114.7 115.0 115.4 127.3 117.2 118.0 119.3 118.9 120.4 121.5 123.7 125.5 12
04:11:31 edge flags: sea N/S/W/E 0/0/0/0, chan 15/8/10/9, water 180/390/0/180, rain total row 0 mean 9 mm vs box 8 mm
04:11:32 Manning n: channel/water 0.035, land mean 0.084
04:11:33 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 8.19 -> 5.31 mm (65% kept); solver infiltration off
04:11:35 LF_INFLOW=file: 5 inflow point sources at [('INM101', 1747, 60), ('INM102', 60, 883), ('INM103', 2006, 60), ('INM104', 60, 1568), ('INM105', 60, 2482)]
04:11:36 rain: max 55 mm, mean 53 mm over 18 h; missing []
04:11:36 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput
04:11:37 rain: max 57 mm, mean 54 mm over 18 h; missing []
04:11:37 effective rain (CN) mean 8 mm of 53 mm (15%)
04:11:37 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
04:11:37 edges (model DEM): N: nan 0, z 92.1..144.9, median 113.4, >1 m below inner 6 | S: nan 0, z 75.9..127.4, median 82.0, >1 m below inner 1 | W: nan 0, z 98.4..146.8, median 115.1, >1 m below inner 14 | E: nan 0, z 75.7..106.5, median 80.5, >1 m below inner 10
04:11:37 model row 0 every 20th cell: 132.6 132.6 132.8 134.0 134.7 133.7 134.4 135.2 144.9 133.6 133.9 132.3 132.3 132.8 133.2 133.4 131.4 129.9 129.1 129.0 130.4 130.2 129.1 130.0 130.7 129.2 127.5 125.7 122.9 119.8 116.6 114.8 113.9 113.6 113.4 113.5 113.5 113.6 113.3 113.4 113.4 113.4 113.4 113.2 113.7 115.0 114.4 114.6 114.7 115.0 115.4 127.3 117.2 118.0 119.3 118.9 120.4 121.5 123.7 125.5 12
04:11:37 edge flags: sea N/S/W/E 0/0/0/0, chan 15/8/10/9, water 180/390/0/180, rain total row 0 mean 9 mm vs box 8 mm
04:11:38 Manning n: channel/water 0.035, land mean 0.084
04:11:38 effective rain (CN) mean 8 mm of 54 mm (15%)
04:11:38 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
04:11:38 edges (model DEM): N: nan 0, z 92.1..144.9, median 113.4, >1 m below inner 6 | S: nan 0, z 75.9..127.4, median 82.0, >1 m below inner 1 | W: nan 0, z 98.4..146.8, median 115.1, >1 m below inner 14 | E: nan 0, z 75.7..106.5, median 80.5, >1 m below inner 10
04:11:38 model row 0 every 20th cell: 132.6 132.6 132.8 134.0 134.7 133.7 134.4 135.2 144.9 133.6 133.9 132.3 132.3 132.8 133.2 133.4 131.4 129.9 129.1 129.0 130.4 130.2 129.1 130.0 130.7 129.2 127.5 125.7 122.9 119.8 116.6 114.8 113.9 113.6 113.4 113.5 113.5 113.6 113.3 113.4 113.4 113.4 113.4 113.2 113.7 115.0 114.4 114.6 114.7 115.0 115.4 127.3 117.2 118.0 119.3 118.9 120.4 121.5 123.7 125.5 12
04:11:38 edge flags: sea N/S/W/E 0/0/0/0, chan 15/8/10/9, water 180/390/0/180, rain total row 0 mean 9 mm vs box 8 mm
04:11:39 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 7.7 -> 5.31 mm (69% kept); solver infiltration off
04:11:39 Manning n: channel/water 0.035, land mean 0.084
04:11:40 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 8.19 -> 5.31 mm (65% kept); solver infiltration off
04:11:41 LF_INFLOW=file: 5 inflow point sources at [('INM101', 1747, 60), ('INM102', 60, 883), ('INM103', 2006, 60), ('INM104', 60, 1568), ('INM105', 60, 2482)]
04:11:41 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
04:11:41 LF_DRAINNET_MASSDOT: {"in_box": 108, "status_dropped": 0, "not_inlet": 0, "near_network_cb": 100, "used": 8}
04:11:42 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput
04:11:42 LF_INFLOW=file: 5 inflow point sources at [('INM101', 1747, 60), ('INM102', 60, 883), ('INM103', 2006, 60), ('INM104', 60, 1568), ('INM105', 60, 2482)]
04:11:42 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
04:11:43 LF_DRAINNET_MASSDOT: {"in_box": 108, "status_dropped": 0, "not_inlet": 0, "near_network_cb": 100, "used": 8}
04:11:43 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput
04:11:45 rain: max 17 mm, mean 15 mm over 18 h; missing []
04:11:46 LF_DRAINNET: inflow series cut per chunk: 5 sources
04:11:46 LF_DRAINNET coupling: {"nodes": 2147, "pipes": 1949, "inlets": 1249, "free_inlets": 8, "inlet_q_m3s": 0.0868, "outlets_mapped": 126, "outlets_dead_end_near_water": 14, "outlets_box_edge": 12, "dead_ends_surcharging": 113, "network": {"pipes": 1949, "dropped_loop_edges": 21, "outlets": 152, "dead_ends": 113, "slope_source": {"filled": 1543, "layer": 391, "floor": 15}, "capacity_m3s_p10_p50
04:11:46 effective rain (CN) mean 1 mm of 15 mm (6%)
04:11:46 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
04:11:47 edges (model DEM): N: nan 0, z 92.1..144.9, median 113.4, >1 m below inner 6 | S: nan 0, z 75.9..127.4, median 82.0, >1 m below inner 1 | W: nan 0, z 98.4..146.8, median 115.1, >1 m below inner 14 | E: nan 0, z 75.7..106.5, median 80.5, >1 m below inner 10
04:11:47 model row 0 every 20th cell: 132.6 132.6 132.8 134.0 134.7 133.7 134.4 135.2 144.9 133.6 133.9 132.3 132.3 132.8 133.2 133.4 131.4 129.9 129.1 129.0 130.4 130.2 129.1 130.0 130.7 129.2 127.5 125.7 122.9 119.8 116.6 114.8 113.9 113.6 113.4 113.5 113.5 113.6 113.3 113.4 113.4 113.4 113.4 113.2 113.7 115.0 114.4 114.6 114.7 115.0 115.4 127.3 117.2 118.0 119.3 118.9 120.4 121.5 123.7 125.5 12
04:11:47 edge flags: sea N/S/W/E 0/0/0/0, chan 15/8/10/9, water 180/390/0/180, rain total row 0 mean 1 mm vs box 1 mm
04:11:47 Manning n: channel/water 0.035, land mean 0.084
04:11:48 LF_DRAINNET: inflow series cut per chunk: 5 sources
04:11:48 LF_DRAINNET coupling: {"nodes": 2147, "pipes": 1949, "inlets": 1249, "free_inlets": 8, "inlet_q_m3s": 0.1736, "outlets_mapped": 126, "outlets_dead_end_near_water": 14, "outlets_box_edge": 12, "dead_ends_surcharging": 111, "network": {"pipes": 1949, "dropped_loop_edges": 21, "outlets": 152, "dead_ends": 111, "slope_source": {"filled": 1543, "layer": 391, "floor": 15}, "capacity_m3s_p10_p50
04:11:48 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 0.98 -> 0.59 mm (60% kept); solver infiltration off
04:11:49 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
04:11:49 LF_DRAINNET: inflow series cut per chunk: 5 sources
04:11:49 LF_DRAINNET coupling: {"nodes": 0, "pipes": 0, "inlets": 0, "free_inlets": 0, "inlet_q_m3s": 0.0868, "outlets_mapped": 0, "outlets_dead_end_near_water": 0, "outlets_box_edge": 0, "dead_ends_surcharging": 0, "network": {"pipes": 0, "dropped_loop_edges": 0, "outlets": 0, "dead_ends": 0, "slope_source": {}, "capacity_m3s_p10_p50_p90": [0.0, 0.0, 0.0]}, "engine": "simple"}
04:11:50 LF_INFLOW=file: 5 inflow point sources at [('INM101', 1747, 60), ('INM102', 60, 883), ('INM103', 2006, 60), ('INM104', 60, 1568), ('INM105', 60, 2482)]
04:11:51 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput
04:11:53 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
04:11:53 LF_DRAINNET_MASSDOT: {"in_box": 108, "status_dropped": 0, "not_inlet": 0, "near_network_cb": 100, "used": 8}
04:11:57 LF_DRAINNET: inflow series cut per chunk: 5 sources
04:11:57 LF_DRAINNET coupling: {"nodes": 2147, "pipes": 1949, "inlets": 1249, "free_inlets": 8, "inlet_q_m3s": 0.0, "outlets_mapped": 126, "outlets_dead_end_near_water": 14, "outlets_box_edge": 12, "dead_ends_surcharging": 112, "network": {"pipes": 1949, "dropped_loop_edges": 21, "outlets": 152, "dead_ends": 112, "slope_source": {"filled": 1543, "layer": 391, "floor": 15}, "capacity_m3s_p10_p50_p9
04:17:11 LF_DRAINNET chunk 12/216: removed 2473 m3, surcharge 0 m3, nodes overflowing 3
04:18:03 LF_DRAINNET chunk 12/216: removed 0 m3, surcharge 0 m3, nodes overflowing 0
04:21:53 LF_DRAINNET chunk 12/216: removed 2467 m3, surcharge 0 m3, nodes overflowing 4
04:22:55 LF_DRAINNET chunk 12/216: removed 0 m3, surcharge 0 m3, nodes overflowing 0
04:23:03 LF_DRAINNET chunk 24/216: removed 5964 m3, surcharge 0 m3, nodes overflowing 3
04:23:29 LF_DRAINNET chunk 24/216: removed 0 m3, surcharge 0 m3, nodes overflowing 0
04:28:56 LF_DRAINNET chunk 36/216: removed 9733 m3, surcharge 0 m3, nodes overflowing 3
04:29:18 LF_DRAINNET chunk 36/216: removed 0 m3, surcharge 0 m3, nodes overflowing 0
04:29:37 LF_DRAINNET chunk 12/216: removed 2300 m3, surcharge 0 m3, nodes overflowing 2
04:29:47 peak wet (hmax >= 10 cm, land) 4.7 km2; largest snapshot wet area 1.9 km2; 577 snapshots
04:29:47 flux files scaled by 20 (unit-width q from the CUDA solver -> m3/s)
04:30:51 LF_DRAINNET chunk 24/216: removed 5960 m3, surcharge 0 m3, nodes overflowing 4
04:31:01 LF_DRAINNET chunk 24/216: removed 0 m3, surcharge 0 m3, nodes overflowing 0
04:34:55 LF_DRAINNET chunk 48/216: removed 13572 m3, surcharge 0 m3, nodes overflowing 3
04:35:29 LF_DRAINNET chunk 48/216: removed 0 m3, surcharge 0 m3, nodes overflowing 0
04:39:12 LF_DRAINNET chunk 36/216: removed 9733 m3, surcharge 0 m3, nodes overflowing 4
04:40:05 LF_DRAINNET chunk 36/216: removed 0 m3, surcharge 0 m3, nodes overflowing 0
04:40:51 LF_DRAINNET chunk 60/216: removed 17395 m3, surcharge 0 m3, nodes overflowing 3
04:42:32 LF_DRAINNET chunk 60/216: removed 0 m3, surcharge 0 m3, nodes overflowing 0
04:46:44 LF_DRAINNET chunk 72/216: removed 21204 m3, surcharge 0 m3, nodes overflowing 3
04:47:14 LF_DRAINNET chunk 48/216: removed 13598 m3, surcharge 0 m3, nodes overflowing 4
04:50:26 LF_DRAINNET chunk 48/216: removed 0 m3, surcharge 0 m3, nodes overflowing 0
04:52:33 LF_DRAINNET chunk 84/216: removed 25008 m3, surcharge 0 m3, nodes overflowing 3
04:54:37 LF_DRAINNET chunk 72/216: removed 0 m3, surcharge 0 m3, nodes overflowing 0
04:55:03 LF_DRAINNET chunk 60/216: removed 17452 m3, surcharge 0 m3, nodes overflowing 4
04:59:24 LF_DRAINNET chunk 24/216: removed 6545 m3, surcharge 296 m3, nodes overflowing 20
04:59:33 LF_DRAINNET chunk 96/216: removed 29433 m3, surcharge 45 m3, nodes overflowing 15
05:02:15 LF_DRAINNET chunk 60/216: removed 0 m3, surcharge 0 m3, nodes overflowing 0
05:03:06 LF_DRAINNET chunk 72/216: removed 21290 m3, surcharge 0 m3, nodes overflowing 4
05:06:20 LF_DRAINNET chunk 84/216: removed 0 m3, surcharge 0 m3, nodes overflowing 0
05:10:18 LF_DRAINNET chunk 108/216: removed 38275 m3, surcharge 2584 m3, nodes overflowing 141
05:10:44 LF_DRAINNET chunk 84/216: removed 25121 m3, surcharge 0 m3, nodes overflowing 4
05:20:13 LF_DRAINNET chunk 72/216: removed 0 m3, surcharge 0 m3, nodes overflowing 0
05:20:18 LF_DRAINNET chunk 96/216: removed 29648 m3, surcharge 45 m3, nodes overflowing 16
05:21:30 LF_DRAINNET chunk 96/216: removed 0 m3, surcharge 0 m3, nodes overflowing 0
05:22:07 LF_DRAINNET chunk 120/216: removed 57575 m3, surcharge 11214 m3, nodes overflowing 241
05:23:22 fluxes: 577 snapshots read in 3215s; gauge peak flow 
05:24:19 LISFLOOD-FP run 6233s
05:24:19 tion formulation for floodplain flow
manningfile = n.asc
dynamicrainfile = rain.nc
bcifile = run.bci
startfile = start.wd
bdyfile = run.bdy
qoutput
hazard

Hazard mode on
infilfile = inlets.asc
Reading parameters done.

Reading command line.
Reading command line done.


Start Date: 9/12/2026 
Start Time: 3:40:26 

Loading DEM1200x1200
BL corner	(172800.000000,887000.000000)
NODATA_value	-9999.000000
Done.

Loading startfile Done.

Loading boundary condition IDs
FREE on N side start 172800.000000 end 175200.000000
FREE on S side start 172800.000000 end 175200.000000
FREE on W side start 887000.000000 end 889400.000000
FREE on E side start 887000.000000 end 889400.000000
QVAR at point [172861.000000,888033.000000] (30,683) INW101
QVAR at point [175187.000000,889339.000000] (1193,30) INW102
Done.

Loading time varying boundary conditions
bdy INW101 read.
bdy INW102 read.
Done.

Loading floodplain Manning's n dataDone.

Loading distributed infiltration dataDone.

Porosity off
Floodplain infiltration set at: 0.0000000000 ms-1


Starting time steps: acceleration mode

loop time 6230.000000
Finished.


Finish Date: 9/12/2026 
Finish Time: 5:24:19 


  Total computation time: 103.87 mins


05:24:33 peak wet (hmax >= 10 cm, land) 0.4 km2; largest snapshot wet area 0.3 km2; 37 snapshots
05:24:47 fluxes: 37 snapshots read in 14s; gauge peak flow 
05:25:09 velocity ({'snapshots': 37, 'vmax_source': 'maxVc (every time step)', 'dv_source': 'max(snapshot h x speed, maxVc x maxVcd)'}): peak speed on wet land p50/p95/max 0.54/13.60/87.25 m/s, peak dv max 563.66 m2/s, 22s
05:25:12 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_aug2021_proto_fg_W1_2m_bi/out
05:25:34 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120900_m0/out
05:33:33 LF_DRAINNET chunk 132/216: removed 77995 m3, surcharge 20798 m3, nodes overflowing 249
05:36:37 LF_DRAINNET chunk 108/216: removed 0 m3, surcharge 0 m3, nodes overflowing 0
05:36:39 LF_DRAINNET chunk 108/216: removed 39711 m3, surcharge 3028 m3, nodes overflowing 156
05:38:12 LF_DRAINNET chunk 84/216: removed 0 m3, surcharge 0 m3, nodes overflowing 0
05:41:50 LF_DRAINNET chunk 36/216: removed 21098 m3, surcharge 3577 m3, nodes overflowing 39
05:45:11 LF_DRAINNET chunk 144/216: removed 97755 m3, surcharge 29979 m3, nodes overflowing 252
05:52:17 LF_DRAINNET chunk 120/216: removed 0 m3, surcharge 0 m3, nodes overflowing 0
05:55:37 LF_DRAINNET chunk 120/216: removed 71080 m3, surcharge 18550 m3, nodes overflowing 318
05:55:54 LISFLOOD-FP run 8037s
05:55:54 rd

Hazard mode on
infilfile = inlets.asc
Reading parameters done.

Reading command line.
Reading command line done.


Start Date: 9/12/2026 
Start Time: 3:41:57 

Loading DEM480x480
BL corner	(176600.000000,918400.000000)
NODATA_value	-9999.000000
Done.

Loading startfile Done.

Loading boundary condition IDs
FREE on N side start 176600.000000 end 179000.000000
FREE on S side start 176600.000000 end 179000.000000
FREE on W side start 918400.000000 end 920800.000000
FREE on E side start 918400.000000 end 920800.000000
QVAR at point [178937.500000,919757.500000] (467,208) INL101
QVAR at point [177007.500000,920737.500000] (81,12) INL102
QVAR at point [176662.500000,919877.500000] (12,184) INL103
QVAR at point [178217.500000,918462.500000] (323,467) INL104
Done.

Loading time varying boundary conditions
bdy INL101 read.
bdy INL102 read.
bdy INL103 read.
bdy INL104 read.
Done.

Loading floodplain Manning's n dataDone.

Loading distributed infiltration dataDone.

Porosity off
Floodplain infiltration set at: 0.0000000000 ms-1


Starting time steps: acceleration mode

loop time 8036.000000
Finished.


Finish Date: 9/12/2026 
Finish Time: 5:55:54 


  Total computation time: 133.95 mins


05:55:57 peak wet (hmax >= 10 cm, land) 0.5 km2; largest snapshot wet area 0.4 km2; 73 snapshots
05:56:00 fluxes: 73 snapshots read in 3s; gauge peak flow 
05:56:05 velocity ({'snapshots': 73, 'vmax_source': 'maxVc (every time step)', 'dv_source': 'max(snapshot h x speed, maxVc x maxVcd)'}): peak speed on wet land p50/p95/max 0.42/4.10/47.44 m/s, peak dv max 23.11 m2/s, 5s
05:56:06 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_sep2023_proto_fg_L1_5m_bi/out
05:56:30 LF_DRAINNET chunk 156/216: removed 116664 m3, surcharge 38520 m3, nodes overflowing 253
06:00:04 LF_DRAINNET chunk 96/216: removed 0 m3, surcharge 0 m3, nodes overflowing 0
06:07:59 LF_DRAINNET chunk 168/216: removed 134398 m3, surcharge 46162 m3, nodes overflowing 257
06:08:01 LF_DRAINNET chunk 132/216: removed 0 m3, surcharge 0 m3, nodes overflowing 0
06:13:12 LISFLOOD-FP run 9137s
06:13:12 d line.
Reading command line done.


Start Date: 9/12/2026 
Start Time: 3:40:56 

Loading DEM2600x2400
BL corner	(196200.000000,898000.000000)
NODATA_value	-9999.000000
Done.

Loading startfile Done.

Loading boundary condition IDs
FREE on N side start 196200.000000 end 198800.000000
FREE on S side start 196200.000000 end 198800.000000
FREE on W side start 898000.000000 end 900400.000000
FREE on E side start 898000.000000 end 900400.000000
QVAR at point [196260.500000,898652.500000] (60,1747) INM101
QVAR at point [197083.500000,900339.500000] (883,60) INM102
QVAR at point [196260.500000,898393.500000] (60,2006) INM103
QVAR at point [197768.500000,900339.500000] (1568,60) INM104
QVAR at point [198682.500000,900339.500000] (2482,60) INM105
Done.

Loading time varying boundary conditions
bdy INM101 read.
bdy INM102 read.
bdy INM103 read.
bdy INM104 read.
bdy INM105 read.
Done.

Loading floodplain Manning's n dataDone.

Loading distributed infiltration dataDone.

Porosity off
Floodplain infiltration set at: 0.0000000000 ms-1


Starting time steps: acceleration mode

loop time 9126.000000
Finished.


Finish Date: 9/12/2026 
Finish Time: 6:13:12 


  Total computation time: 152.22 mins


06:14:07 peak wet (hmax >= 10 cm, land) 0.2 km2; largest snapshot wet area 0.1 km2; 37 snapshots
06:14:43 LF_DRAINNET chunk 132/216: removed 107367 m3, surcharge 37699 m3, nodes overflowing 325
06:15:00 fluxes: 37 snapshots read in 53s; gauge peak flow 
06:16:23 velocity ({'snapshots': 37, 'vmax_source': 'maxVc (every time step)', 'dv_source': 'max(snapshot h x speed, maxVc x maxVcd)'}): peak speed on wet land p50/p95/max 0.15/1.68/113.06 m/s, peak dv max 14.23 m2/s, 83s
```
