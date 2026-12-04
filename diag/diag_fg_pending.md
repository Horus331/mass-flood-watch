# Turing diagnostics: diag_fg_pending

2026-12-04T18:09:13Z on compute-2-05.int.turing.wpi.edu, job 2666670, repo 2c0cca6e6

## disk and quota

```
$ df -h /home/mgeldokla /home/mgeldokla/scratch /home/mgeldokla/scratch/lisflood
Filesystem                                                                                                                                                        Size  Used Avail Use% Mounted on
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/home/1c0b431a-0173-438f-85b5-1dfe3ac805cc     1.8P  1.2P  622T  66% /home
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  622T  66% /scratch
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  622T  66% /scratch
$ readlink -f /home/mgeldokla/scratch
/scratch/mgeldokla
$ quota -s
timeout: failed to run command 'quota': Permission denied
$ bash -c du -sh /home/mgeldokla/scratch/lisflood/* 2>/dev/null | sort -h | tail -n 50
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn100_i20_c
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn100_i20_n
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn100_i38_c
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn100_i38_n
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
29G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_a_m1100z
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_18z_nb10p90
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_18z_nb20p75
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_18z_raw
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_sep2023_18z
34G	/home/mgeldokla/scratch/lisflood/amcnwm_v1
41G	/home/mgeldokla/scratch/lisflood/inlets_v1
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_any
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_t2
$ du -sh /home/mgeldokla/scratch/lisflood
6.5T	/home/mgeldokla/scratch/lisflood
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
short* up 1-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
short* up 1-00:00:00 30 (null) 64+ 512000+
short* up 1-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
long up 7-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
long up 7-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
long up 7-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
long up 7-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
long up 7-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
long up 7-00:00:00 30 (null) 64+ 512000+
long up 7-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
quick up 12:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
quick up 12:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
quick up 12:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
quick up 12:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
quick up 12:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
quick up 12:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
quick up 12:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
quick up 12:00:00 30 (null) 64+ 512000+
quick up 12:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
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
2600464 q_dm_sep2022_vp_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2664522 q_fg_aug2023b_20m_solve short PENDING 0:00 4:00:00 (Priority) gres/gpu:1
2664517 q_fg_aug2021_20m_solve short PENDING 0:00 4:00:00 (Priority) gres/gpu:1
2664515 q_fg_L2_10m_solve short PENDING 0:00 4:00:00 (Priority) gres/gpu:1
2664510 q_fg_sep2023_20m_solve short PENDING 0:00 4:00:00 (Priority) gres/gpu:1
2664526 q_fg_M1_10m_post short PENDING 0:00 2:00:00 (Dependency) N/A
2664525 q_fg_M1_10m_solve short PENDING 0:00 4:00:00 (Dependency) gres/gpu:1
2664524 q_fg_inflows_aug2023b short PENDING 0:00 30:00 (Dependency) N/A
2664523 q_fg_aug2023b_20m_post short PENDING 0:00 6:00:00 (Dependency) N/A
2664521 q_fg_W1_10m_post short PENDING 0:00 2:00:00 (Dependency) N/A
2664520 q_fg_W1_10m_solve short PENDING 0:00 4:00:00 (Dependency) gres/gpu:1
2664519 q_fg_inflows_aug2021 short PENDING 0:00 30:00 (Dependency) N/A
2664518 q_fg_aug2021_20m_post short PENDING 0:00 6:00:00 (Dependency) N/A
2664516 q_fg_L2_10m_post short PENDING 0:00 2:00:00 (Dependency) N/A
2664514 q_fg_L1_10m_post short PENDING 0:00 2:00:00 (Dependency) N/A
2664513 q_fg_L1_10m_solve short PENDING 0:00 4:00:00 (Dependency) gres/gpu:1
2664512 q_fg_inflows_sep2023 short PENDING 0:00 30:00 (Dependency) N/A
2664511 q_fg_sep2023_20m_post short PENDING 0:00 6:00:00 (Dependency) N/A
2666668 flood_queue short PENDING 0:00 20:00 (BeginTime) N/A
2666670 q_diag_fg_pending short RUNNING 0:14 15:00 compute-2-05 N/A
array tasks expanded: 20, job records: 20
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2600464 short     mgeldokl     121985          0      54675      66305          6       1000
        2664510 short     mgeldokl      67906          0        596      66305          6       1000
        2664511 short     mgeldokl      67906          0        596      66305          6       1000
        2664512 short     mgeldokl      67906          0        596      66305          5       1000
        2664513 short     mgeldokl      67906          0        596      66305          6       1000
        2664514 short     mgeldokl      67906          0        596      66305          6       1000
        2664515 short     mgeldokl      67906          0        596      66305          6       1000
        2664516 short     mgeldokl      67906          0        596      66305          6       1000
        2664517 short     mgeldokl      67906          0        596      66305          6       1000
        2664518 short     mgeldokl      67906          0        596      66305          6       1000
        2664519 short     mgeldokl      67906          0        596      66305          5       1000
        2664520 short     mgeldokl      67906          0        596      66305          6       1000
        2664521 short     mgeldokl      67906          0        596      66305          6       1000
        2664522 short     mgeldokl      67906          0        596      66305          6       1000
        2664523 short     mgeldokl      67906          0        596      66305          6       1000
        2664524 short     mgeldokl      67906          0        596      66305          5       1000
        2664525 short     mgeldokl      67906          0        596      66305          6       1000
        2664526 short     mgeldokl      67906          0        596      66305          6       1000
        2666668 short     mgeldokl      67310          0          0      66305          5       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G mixed
      4 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G mixed-
      7 aswin-02 EPYC-7543 (null) reserved
      1 compute-2-05 EPYC-7543,AMD (null) allocated
      7 compute-2-01 EPYC-7543,AMD (null) mixed
      8 compute-3-01 EPYC-9654,AMD (null) mixed
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G mixed-
      2 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G mixed-
      1 compute-4-03 Intel,6767P (null) allocated
      1 compute-4-01 Intel,6767P (null) idle
      5 compute-4-02 Intel,6767P (null) mixed
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G reserved
      3 gpu-5-25 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed
      9 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed-
      1 gpu-6-17 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G drained
      4 gpu-6-04 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed
     15 gpu-6-01 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed-
      1 gpu-3-01 V100 gpu:V100:10(S:0-1),gpumem:no_consume:32G drained
      1 $ sinfo -N -p short -o %N %f %G %T --noheader
$ squeue -p short -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2413510 ttjokro 173732 N/A DependencyNeverSatisfied
2210407 zhuang5 157902 N/A DependencyNeverSatisfied
2210346 zhuang5 157902 N/A DependencyNeverSatisfied
2422034 bluitel 145465 N/A DependencyNeverSatisfied
2589697 zhuang5 130689 N/A Dependency
2600464 mgeldokla 121985 N/A DependencyNeverSatisfied
2426714 aakarande 107239 N/A DependencyNeverSatisfied
2426715 aakarande 107237 N/A Dependency
2426647 aakarande 107237 N/A DependencyNeverSatisfied
2562718 kle6 99932 gres/gpu:2 Priority
2639607 vajagadeesh 80684 N/A DependencyNeverSatisfied
2639732 vajagadeesh 80649 N/A DependencyNeverSatisfied
2639864 vajagadeesh 80590 N/A DependencyNeverSatisfied
2641633 vajagadeesh 80019 N/A DependencyNeverSatisfied
2618167_[0-3,5-7] rvwani 79257 gres/gpu:4 Priority
2644072 vajagadeesh 79165 N/A DependencyNeverSatisfied
2596010_11 rvwani 77712 gres/gpu:4 Priority
2632058 wzhao8 77196 gres/gpu:1,gres/gpumem:44G Priority
2596010_13 rvwani 76484 gres/gpu:4 Priority
2654632_[0-24%10] ynooran 71841 gres/gpu:1 Dependency
2626647_[6-11] rvwani 70200 gres/gpu:1 Priority
2651476 wzhao8 69121 N/A Dependency
2651481 wzhao8 69120 N/A Dependency
2666460_[2-24%8] ynooran 68730 gres/gpu:1 Priority
2664522 mgeldokla 67906 gres/gpu:1 Priority
2664517 mgeldokla 67906 gres/gpu:1 Priority
2664515 mgeldokla 67906 gres/gpu:1 Priority
2664510 mgeldokla 67906 gres/gpu:1 Priority
2664526 mgeldokla 67906 N/A Dependency
2664525 mgeldokla 67906 gres/gpu:1 Dependency
2664524 mgeldokla 67906 N/A Dependency
2664523 mgeldokla 67906 N/A Dependency
2664521 mgeldokla 67906 N/A Dependency
2664520 mgeldokla 67906 gres/gpu:1 Dependency
2664519 mgeldokla 67906 N/A Dependency
2664518 mgeldokla 67906 N/A Dependency
2664516 mgeldokla 67906 N/A Dependency
2664514 mgeldokla 67906 N/A Dependency
2664513 mgeldokla 67906 gres/gpu:1 Dependency
2664512 mgeldokla 67906 N/A Dependency
2664511 mgeldokla 67906 N/A Dependency
2666668 mgeldokla 67310 N/A BeginTime
2663935 wzhao8 66089 N/A Dependency
2663930 wzhao8 66089 N/A Dependency
2645004 mataeikachooei 66049 gres/gpu:4 Priority
2645003 mataeikachooei 66049 gres/gpu:4 Priority
2645002 mataeikachooei 66049 gres/gpu:4 Priority
2645001 mataeikachooei 66049 gres/gpu:4 Priority
2623115 egsmith 63343 gres/gpu:1 Dependency
2666671 afrenk 53563 N/A Priority
2659302 ajamali 45829 gres/gpu:H200:1 Priority
2664472 rsaadatifard 44643 gres/gpu:1 Priority
2664473 rsaadatifard 44643 gres/gpu:1 Priority
2664474 rsaadatifard 44643 gres/gpu:1 Priority
2664475 rsaadatifard 44643 gres/gpu:1 Priority
2664476 rsaadatifard 44643 gres/gpu:1 Priority
2664477 rsaadatifard 44643 gres/gpu:1 Priority
2664478 rsaadatifard 44643 gres/gpu:1 Priority
2664479 rsaadatifard 44643 gres/gpu:1 Priority
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2645989 wzhao8 79481 gres/gpu:1,gres/gpumem:33G Nodes required for job are DOWN, DRAINED or reserved for jobs in higher priority partitions
2646002 wzhao8 79480 gres/gpu:1,gres/gpumem:44G QOSMaxGRESPerUser
2646129 wzhao8 79402 gres/gpu:1,gres/gpumem:44G QOSMaxGRESPerUser
2646247 wzhao8 79386 gres/gpu:1,gres/gpumem:44G QOSMaxGRESPerUser
2651458 wzhao8 78126 gres/gpu:1 QOSMaxGRESPerUser
2651480 wzhao8 78121 gres/gpu:L40S:1 Dependency
2666462 ynooran 77729 N/A Dependency
2663929 wzhao8 75092 gres/gpu:1 QOSMaxGRESPerUser
2663934 wzhao8 75089 gres/gpu:L40S:1 Dependency
2666660 tvnguyen 54358 gres/gpu:H200:1 Priority
2666661 tvnguyen 54358 gres/gpu:H200:1 Dependency
2647909 cgaddipati 18886 gres/gpu:rtx_pro_6000_b:1 Priority
2647911 cgaddipati 18886 gres/gpu:rtx_pro_6000_b:1 Priority
2647913 cgaddipati 18886 gres/gpu:rtx_pro_6000_b:1 Priority
2647915 cgaddipati 18886 gres/gpu:rtx_pro_6000_b:1 Priority
2665982 pbaskar 14390 gres/gpu:rtx_pro_6000_b:1 Priority
2647916 cgaddipati 9886 gres/gpu:rtx_pro_6000_b:1 Dependency
2647914 cgaddipati 9886 gres/gpu:rtx_pro_6000_b:1 Dependency
2647912 cgaddipati 9886 gres/gpu:rtx_pro_6000_b:1 Dependency
2647910 cgaddipati 9886 gres/gpu:rtx_pro_6000_b:1 Dependency
2647908 cgaddipati 9886 gres/gpu:rtx_pro_6000_b:1 Dependency
2647906 cgaddipati 9886 gres/gpu:rtx_pro_6000_b:1 Dependency
2647905 cgaddipati 9886 gres/gpu:rtx_pro_6000_b:1 Dependency
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
     16 N/A compute-2-08
      4 N/A whitehill-0-02
      4 N/A compute-3-06
      3 gres/gpu:H200:1 gpu-5-31
      3 gres/gpu:1 gpu-5-42
      3 gres/gpu:1 gpu-4-15
      3 gres/gpu:1 gpu-4-12
      3 gres/gpu:1 gpu-4-11
      2 gres/gpu:1,gres/gpumem:80G gpu-4-14
      2 gres/gpu:1,gres/gpumem:46G gpu-5-41
      2 gres/gpu:1,gres/gpumem:46G gpu-5-21
      2 gres/gpu:1,gres/gpumem:45G gpu-5-26
      2 gres/gpu:1,gres/gpumem:40G gpu-5-43
      2 gres/gpu:1,gres/gpumem:24G gpu-5-44
      2 gres/gpu:1,gres/gpumem:24G gpu-5-22
      2 gres/gpu:1 whitehill-0-02
      2 gres/gpu:1 gpu-6-18
      2 gres/gpu:1 gpu-6-16
      2 gres/gpu:1 gpu-6-14
      2 gres/gpu:1 gpu-6-13
      2 gres/gpu:1 gpu-6-09
      2 gres/gpu:1 gpu-6-05
      2 gres/gpu:1 gpu-6-04
      2 gres/gpu:1 gpu-6-02
      2 gres/gpu:1 gpu-5-43
      2 gres/gpu:1 gpu-5-24
      2 gres/gpu:1 gpu-5-11
      2 gres/gpu:1 gpu-4-14
      2 N/A gpu-5-25
      2 N/A compute-4-05
$ sinfo -p short -N -o %N %G %C %T --noheader
aswin-02 (null) 0/64/0/64 reserved
aswin-03 (null) 0/64/0/64 reserved
aswin-04 (null) 0/64/0/64 reserved
aswin-05 (null) 0/64/0/64 reserved
aswin-06 (null) 0/64/0/64 reserved
aswin-07 (null) 0/64/0/64 reserved
aswin-08 (null) 0/64/0/64 reserved
compute-2-01 (null) 60/4/0/64 mixed
compute-2-02 (null) 56/8/0/64 mixed
compute-2-03 (null) 38/26/0/64 mixed
compute-2-04 (null) 62/2/0/64 mixed
compute-2-05 (null) 64/0/0/64 allocated
compute-2-06 (null) 49/15/0/64 mixed
compute-2-07 (null) 14/50/0/64 mixed
compute-2-08 (null) 52/12/0/64 mixed
compute-3-01 (null) 119/73/0/192 mixed
compute-3-02 (null) 188/4/0/192 mixed
compute-3-03 (null) 66/126/0/192 mixed
compute-3-04 (null) 190/2/0/192 mixed
compute-3-05 (null) 78/114/0/192 mixed
compute-3-06 (null) 82/110/0/192 mixed
compute-3-07 (null) 30/162/0/192 mixed
compute-3-08 (null) 64/128/0/192 mixed
compute-4-01 (null) 0/128/0/128 idle
compute-4-02 (null) 12/116/0/128 mixed
compute-4-03 (null) 128/0/0/128 allocated
compute-4-05 (null) 81/47/0/128 mixed
compute-4-06 (null) 31/97/0/128 mixed
compute-4-07 (null) 26/102/0/128 mixed
compute-4-08 (null) 106/22/0/128 mixed
gpu-3-01 gpu:V100:10(S:0-1),gpumem:no_consume:32G 0/0/80/80 drained
gpu-4-11 gpu:A100:4,gpumem:no_consume:80G 28/36/0/64 mixed-
gpu-4-12 gpu:A100:4,gpumem:no_consume:80G 36/28/0/64 mixed-
gpu-4-14 gpu:A100:4,gpumem:no_consume:80G 32/32/0/64 mixed-
gpu-4-15 gpu:A100:4,gpumem:no_consume:80G 42/22/0/64 mixed-
gpu-5-11 gpu:H100:4(S:0-1),gpumem:no_consume:80G 16/112/0/128 mixed-
gpu-5-21 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 16/80/0/96 mixed-
gpu-5-22 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 18/78/0/96 mixed-
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 16/80/0/96 mixed-
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 22/74/0/96 mixed-
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 76/20/0/96 mixed
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 28/68/0/96 mixed-
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 14/82/0/96 mixed-
gpu-5-28 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 44/52/0/96 mixed
gpu-5-31 gpu:H200:8(S:0-1),gpumem:no_consume:141G 44/84/0/128 mixed-
gpu-5-32 gpu:H200:8(S:0-1),gpumem:no_consume:141G 36/92/0/128 mixed-
gpu-5-41 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 52/44/0/96 mixed-
gpu-5-42 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 14/82/0/96 mixed-
gpu-5-43 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 42/54/0/96 mixed-
gpu-5-44 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 46/50/0/96 mixed
gpu-6-01 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 24/72/0/96 mixed-
gpu-6-02 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-03 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 36/60/0/96 mixed-
gpu-6-04 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-05 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-06 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 4/92/0/96 mixed-
gpu-6-07 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 36/60/0/96 mixed-
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 22/74/0/96 mixed-
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 38/58/0/96 mixed-
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 24/72/0/96 mixed-
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-14 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 10/86/0/96 mixed-
gpu-6-15 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 drained
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 40/56/0/96 mixed-
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 64/32/0/96 mixed-
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 0/96/0/96 reserved
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 54/58/0/112 mixed
```

## sacct 2664510,2664515,2664517,2664522,2664525

```
$ sacct -P -j 2664510,2664515,2664517,2664522,2664525 --format=JobID,JobName%30,Partition,State,ExitCode,Submit,Start,End,Elapsed,MaxRSS,ReqMem,AllocTRES%60,NodeList
JobID|JobName|Partition|State|ExitCode|Submit|Start|End|Elapsed|MaxRSS|ReqMem|AllocTRES|NodeList
2664510|q_fg_sep2023_20m_solve|short|PENDING|0:0|2026-12-04T16:07:10|Unknown|Unknown|00:00:00||160G||None assigned
2664515|q_fg_L2_10m_solve|short|PENDING|0:0|2026-12-04T16:07:10|Unknown|Unknown|00:00:00||160G||None assigned
2664517|q_fg_aug2021_20m_solve|short|PENDING|0:0|2026-12-04T16:07:10|Unknown|Unknown|00:00:00||160G||None assigned
2664522|q_fg_aug2023b_20m_solve|short|PENDING|0:0|2026-12-04T16:07:10|Unknown|Unknown|00:00:00||160G||None assigned
2664525|q_fg_M1_10m_solve|short|PENDING|0:0|2026-12-04T16:07:10|Unknown|Unknown|00:00:00||160G||None assigned
```
