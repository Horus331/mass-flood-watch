# Turing diagnostics: diag_rr_fail1

2026-12-10T12:25:39Z on compute-2-01.int.turing.wpi.edu, job 2747865, repo 65e852b225

## disk and quota

```
$ df -h /home/mgeldokla /home/mgeldokla/scratch /home/mgeldokla/scratch/lisflood
Filesystem                                                                                                                                                        Size  Used Avail Use% Mounted on
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/home/1c0b431a-0173-438f-85b5-1dfe3ac805cc     1.8P  1.2P  618T  66% /home
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  618T  66% /scratch
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  618T  66% /scratch
$ readlink -f /home/mgeldokla/scratch
/scratch/mgeldokla
$ quota -s
timeout: failed to run command 'quota': Permission denied
$ bash -c du -sh /home/mgeldokla/scratch/lisflood/* 2>/dev/null | sort -h | tail -n 50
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
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121006_m6
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121006_m7
41G	/home/mgeldokla/scratch/lisflood/inlets_v1
41G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120600_m0
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_any
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_t2
195G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_probe_d3_10m_sep2023
$ du -sh /home/mgeldokla/scratch/lisflood
7.9T	/home/mgeldokla/scratch/lisflood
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
short* up 1-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
short* up 1-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
short* up 1-00:00:00 30 (null) 64+ 512000+
short* up 1-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
short* up 1-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
long up 7-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
long up 7-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
long up 7-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
long up 7-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
long up 7-00:00:00 30 (null) 64+ 512000+
long up 7-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
long up 7-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
quick up 12:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
quick up 12:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
quick up 12:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
quick up 12:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
quick up 12:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
quick up 12:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
quick up 12:00:00 30 (null) 64+ 512000+
quick up 12:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
quick up 12:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
research up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
research up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
research up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
research up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
research up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
research up infinite 24 (null) 64+ 512000+
research up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
scavenger up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
scavenger up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
scavenger up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
scavenger up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
scavenger up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
scavenger up infinite 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
scavenger up infinite 31 (null) 64+ 512000+
scavenger up infinite 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
scavenger up infinite 8 gpu:A30:4(S:0-1),gpumem:no_consume:24G 96 244140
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
2747857 q_fg_M1_2m_bic_cpu long PENDING 0:00 1-00:00:00 (Dependency) N/A
2747556 q_fg_L1_1m_bi3 long RUNNING 30:25 7-00:00:00 compute-2-07 N/A
2747559 q_fg_L2_1m_bi3 long RUNNING 30:25 7-00:00:00 compute-2-08 N/A
2600464 q_dm_sep2022_vp_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2680522 q_fg_L2_0p5m_post short PENDING 0:00 12:00:00 (DependencyNeverSatisfied) N/A
2680520 q_fg_L1_0p5m_post short PENDING 0:00 12:00:00 (DependencyNeverSatisfied) N/A
2681622 q_fg_readout_L2_c short PENDING 0:00 1:00:00 (DependencyNeverSatisfied) N/A
2681621 q_fg_readout_L1_c short PENDING 0:00 1:00:00 (Dependency) N/A
2746517 q_rc_aug2021_x2_cn80_i38_n_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746515 q_rc_aug2021_x2_cn80_i20_n_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746513 q_rc_aug2021_x2_cn80_i13_n_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746511 q_rc_aug2021_x2_cn80_i13_c_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746509 q_rc_aug2021_x2_cn100_i38_n_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746507 q_rc_aug2021_x1_cn92_i20_c_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746505 q_rc_aug2021_x1_cn88_i13_n_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746503 q_rc_aug2021_x1_cn84_i38_n_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746501 q_rc_aug2021_x1_cn84_i20_n_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746499 q_rc_aug2021_x1_cn84_i20_c_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746497 q_rc_aug2021_x1_cn80_i38_c_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746495 q_rc_aug2021_x1_cn100_i38_n_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746493 q_rc_aug2021_x1_cn100_i38_c_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746491 q_rc_aug2021_x1_cn100_i13_n_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746489 q_rc_sep2022_x1_cn96_i38_c_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746487 q_rc_sep2022_x1_cn88_i20_n_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746485 q_rc_sep2021_x1_cn96_i38_c_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746483 q_rc_sep2021_x1_cn88_i20_n_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746481 q_rc_jul2023_x1_cn96_i38_c_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746479 q_rc_jul2021_x1_cn96_i38_c_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746477 q_dm_sep2023_d1q_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746475 q_dm_sep2022_imp_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746473 q_dm_jul2021_xv2_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746471 q_dm_aug2023b_d1q_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2746469 q_dm_aug2023_d1q_rr_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2747561 q_raincheck_L2_bi3 short PENDING 0:00 30:00 (Dependency) N/A
2747560 q_fg_L2_readout_bi3 short PENDING 0:00 30:00 (Dependency) N/A
2747558 q_raincheck_L1_bi3 short PENDING 0:00 30:00 (Dependency) N/A
2747557 q_fg_L1_readout_bi3 short PENDING 0:00 30:00 (Dependency) N/A
2747855 flood_queue short PENDING 0:00 20:00 (BeginTime) N/A
2747864 q_raincheck_M1_bic short PENDING 0:00 30:00 (Dependency) N/A
2747863 q_fg_M1_readout_bic1 short PENDING 0:00 30:00 (Dependency) N/A
2747862 q_fg_M1_sinkcheck_bic short PENDING 0:00 30:00 (Dependency) N/A
2747861 q_fg_M1_1m_bic_gpu_post short PENDING 0:00 6:00:00 (Dependency) N/A
2747860 q_fg_M1_1m_bic_gpu_solve short PENDING 0:00 12:00:00 (Dependency) gres/gpu:1
2747859 q_fg_M1_2m_bic_gpu_post short PENDING 0:00 6:00:00 (Dependency) N/A
2747858 q_fg_M1_2m_bic_gpu_solve short PENDING 0:00 12:00:00 (Dependency) gres/gpu:1
2744972_7 q_fcd3_forecast_d3_2026121006_post short RUNNING 1:37:54 8:00:00 compute-2-05 N/A
2744972_6 q_fcd3_forecast_d3_2026121006_post short RUNNING 1:48:30 8:00:00 compute-2-02 N/A
2747856 q_sinkcount_build short RUNNING 0:15 1:00:00 gpu-4-11 gres/gpu:1
2747865 q_diag_rr_fail1 short RUNNING 0:15 30:00 compute-2-01 N/A
array tasks expanded: 49, job records: 49
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2600464 short     mgeldokl     156582          0      95821      59756          6       1000
        2680520 short     mgeldokl      97701          0      36939      59756          6       1000
        2680522 short     mgeldokl      97701          0      36939      59756          6       1000
        2681621 short     mgeldokl      96802          0      36041      59756          5       1000
        2681622 short     mgeldokl      96802          0      36041      59756          5       1000
        2746469 short     mgeldokl      61347          0        585      59756          6       1000
        2746471 short     mgeldokl      61347          0        585      59756          6       1000
        2746473 short     mgeldokl      61347          0        585      59756          6       1000
        2746475 short     mgeldokl      61347          0        585      59756          6       1000
        2746477 short     mgeldokl      61347          0        585      59756          6       1000
        2746479 short     mgeldokl      61347          0        585      59756          6       1000
        2746481 short     mgeldokl      61347          0        585      59756          6       1000
        2746483 short     mgeldokl      61347          0        585      59756          6       1000
        2746485 short     mgeldokl      61347          0        585      59756          6       1000
        2746487 short     mgeldokl      61347          0        585      59756          6       1000
        2746489 short     mgeldokl      61347          0        585      59756          6       1000
        2746491 short     mgeldokl      61347          0        585      59756          6       1000
        2746493 short     mgeldokl      61347          0        585      59756          6       1000
        2746495 short     mgeldokl      61347          0        585      59756          6       1000
        2746497 short     mgeldokl      61347          0        585      59756          6       1000
        2746499 short     mgeldokl      61347          0        585      59756          6       1000
        2746501 short     mgeldokl      61347          0        585      59756          6       1000
        2746503 short     mgeldokl      61347          0        585      59756          6       1000
        2746505 short     mgeldokl      61347          0        585      59756          6       1000
        2746507 short     mgeldokl      61347          0        585      59756          6       1000
        2746509 short     mgeldokl      61347          0        585      59756          6       1000
        2746511 short     mgeldokl      61347          0        585      59756          6       1000
        2746513 short     mgeldokl      61347          0        585      59756          6       1000
        2746515 short     mgeldokl      61347          0        585      59756          6       1000
        2746517 short     mgeldokl      61347          0        585      59756          6       1000
        2747557 short     mgeldokl      60896          0        135      59756          5       1000
        2747558 short     mgeldokl      60896          0        135      59756          5       1000
        2747560 short     mgeldokl      60896          0        135      59756          5       1000
        2747561 short     mgeldokl      60896          0        135      59756          5       1000
        2747855 short     mgeldokl      60761          0          0      59756          5       1000
        2747857 long      mgeldokl      59862          0          0      59756          6        100
        2747858 short     mgeldokl      60761          0          0      59756          6       1000
        2747859 short     mgeldokl      60761          0          0      59756          6       1000
        2747860 short     mgeldokl      60761          0          0      59756          6       1000
        2747861 short     mgeldokl      60761          0          0      59756          6       1000
        2747862 short     mgeldokl      60761          0          0      59756          5       1000
        2747863 short     mgeldokl      60761          0          0      59756          5       1000
        2747864 short     mgeldokl      60761          0          0      59756          5       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G mixed
      1 gpu-4-12 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G mixed
      3 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G mixed-
      7 aswin-02 EPYC-7543 (null) reserved
      8 compute-2-01 EPYC-7543,AMD (null) mixed
      3 compute-3-05 EPYC-9654,AMD (null) idle
      5 compute-3-01 EPYC-9654,AMD (null) mixed
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G mixed-
      2 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G mixed-
      2 compute-4-01 Intel,6767P (null) idle
      5 compute-4-02 Intel,6767P (null) mixed
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G reserved
      1 gpu-5-24 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G drained
      6 gpu-5-22 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed
      5 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed-
      1 gpu-6-17 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G drained
      9 gpu-6-01 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed
     10 gpu-6-03 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed-
      1 gpu-3-01 V100 gpu:V100:10(S:0-1),gpumem:no_consume:32G drained
      1 $ sinfo -N -p short -o %N %f %G %T --noheader
$ squeue -p short -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2413510 ttjokro 173679 N/A DependencyNeverSatisfied
2589697 zhuang5 158006 N/A Dependency
2210407 zhuang5 158006 N/A DependencyNeverSatisfied
2210346 zhuang5 158006 N/A DependencyNeverSatisfied
2600464 mgeldokla 156582 N/A DependencyNeverSatisfied
2422034 bluitel 145721 N/A DependencyNeverSatisfied
2426714 aakarande 107230 N/A DependencyNeverSatisfied
2426715 aakarande 107228 N/A Dependency
2426647 aakarande 107228 N/A DependencyNeverSatisfied
2684774 vajagadeesh 104198 N/A DependencyNeverSatisfied
2680522 mgeldokla 97701 N/A DependencyNeverSatisfied
2680520 mgeldokla 97701 N/A DependencyNeverSatisfied
2691966 vajagadeesh 97631 N/A DependencyNeverSatisfied
2692331 vajagadeesh 97390 N/A DependencyNeverSatisfied
2681622 mgeldokla 96802 N/A DependencyNeverSatisfied
2681621 mgeldokla 96802 N/A Dependency
2694798 vajagadeesh 95722 N/A DependencyNeverSatisfied
2670686_[0,4-5] rvwani 95528 gres/gpu:4 Resources,Priority
2618167_4 rvwani 91526 gres/gpu:4 Priority
2725937_[0-11,27-42,46-48%2] ejchocanocoralla 91452 gres/gpu:H200:1 Priority
2725947_[12-26,43-45%2] ejchocanocoralla 91448 gres/gpu:H200:1 Dependency
2725958 ejchocanocoralla 91437 N/A Dependency
2725973 ejchocanocoralla 91422 N/A Dependency
2725989 ejchocanocoralla 91416 N/A Dependency
2725994 ejchocanocoralla 91411 N/A Dependency
2725993 ejchocanocoralla 91411 N/A Dependency
2726005 ejchocanocoralla 91380 N/A Dependency
2726008 ejchocanocoralla 91376 N/A Dependency
2618167_5 rvwani 88721 gres/gpu:4 Priority
2712496 mataeikachooei 78938 gres/gpu:4 Priority
2596010_11 rvwani 78661 gres/gpu:4 Priority
2734918 wgerych 74277 N/A Dependency
2734917 wgerych 74277 N/A Dependency
2734916 wgerych 74277 N/A Dependency
2734915 wgerych 74277 gres/gpu:1,gres/gpumem:48G Dependency
2734914 wgerych 74277 gres/gpu:1,gres/gpumem:48G Dependency
2734913 wgerych 74277 gres/gpu:1,gres/gpumem:48G DependencyNeverSatisfied
2734912 wgerych 74277 gres/gpu:1,gres/gpumem:48G DependencyNeverSatisfied
2618167_7 rvwani 73902 gres/gpu:4 Priority
2618167_1 rvwani 73900 gres/gpu:4 Priority
2736358 jchang2 73748 gres/gpu:1,gres/gpumem:80G Dependency
2716979_[0-5] pgundu 72944 gres/gpu:H200:1 Priority
2727846 wzhao8 72548 gres/gpu:1,gres/gpumem:44G Priority
2745431 jchang2 70575 gres/gpu:1,gres/gpumem:80G Dependency
2745433 jchang2 70545 gres/gpu:1,gres/gpumem:80G Dependency
2618870 oiguest 69529 gres/gpu:1 Dependency
2618869 oiguest 69529 gres/gpu:1 Dependency
2618868 oiguest 69529 gres/gpu:1 Dependency
2618867 oiguest 69529 gres/gpu:1 Dependency
2618866 oiguest 69529 gres/gpu:1 DependencyNeverSatisfied
2725681_[0-19] adfield 65850 gres/gpu:A100:1 DependencyNeverSatisfied
2725682 adfield 65850 N/A DependencyNeverSatisfied
2744565 wzhao8 64108 N/A Dependency
2744821_[1] ypei 61568 N/A Dependency
2746517 mgeldokla 61347 N/A DependencyNeverSatisfied
2746515 mgeldokla 61347 N/A DependencyNeverSatisfied
2746513 mgeldokla 61347 N/A DependencyNeverSatisfied
2746511 mgeldokla 61347 N/A DependencyNeverSatisfied
2746509 mgeldokla 61347 N/A DependencyNeverSatisfied
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2741935 kle6 17905 gres/gpu:1 Dependency
2741936 kle6 17904 gres/gpu:1 Dependency
2734378 qli7 16928 gres/gpu:A100:1 Nodes required for job are DOWN, DRAINED or reserved for jobs in higher priority partitions
2734654 qli7 16758 gres/gpu:H200:1 Priority
2745786_40 cgaddipati 5035 gres/gpu:1 Priority
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
     23 N/A compute-3-07
     16 N/A compute-4-02
      9 N/A compute-2-08
      5 N/A compute-2-04
      4 gres/gpu:1 gpu-5-28
      4 gres/gpu:1 gpu-4-14
      3 gres/gpu:1 gpu-5-27
      3 gres/gpu:1 gpu-5-26
      3 gres/gpu:1 gpu-5-23
      3 N/A compute-3-04
      3 N/A compute-3-03
      3 N/A compute-2-06
      2 gres/gpu:4 gpu-5-32
      2 gres/gpu:4 gpu-5-31
      2 gres/gpu:1,gres/gpumem:80G gpu-6-06
      2 gres/gpu:1,gres/gpumem:45G gpu-5-22
      2 gres/gpu:1,gres/gpumem:45G gpu-5-21
      2 gres/gpu:1,gres/gpumem:40G gpu-5-41
      2 gres/gpu:1,gres/gpumem:24G gpu-5-42
      2 gres/gpu:1 gpu-6-15
      2 gres/gpu:1 gpu-6-13
      2 gres/gpu:1 gpu-6-11
      2 gres/gpu:1 gpu-6-07
      2 gres/gpu:1 gpu-6-05
      2 gres/gpu:1 gpu-6-01
      2 gres/gpu:1 gpu-5-44
      2 gres/gpu:1 gpu-5-22
      2 gres/gpu:1 gpu-5-21
      2 gres/gpu:1 gpu-4-12
      2 gres/gpu:1 gpu-4-11
$ sinfo -p short -N -o %N %G %C %T --noheader
aswin-02 (null) 0/64/0/64 reserved
aswin-03 (null) 0/64/0/64 reserved
aswin-04 (null) 0/64/0/64 reserved
aswin-05 (null) 0/64/0/64 reserved
aswin-06 (null) 0/64/0/64 reserved
aswin-07 (null) 0/64/0/64 reserved
aswin-08 (null) 0/64/0/64 reserved
compute-2-01 (null) 48/16/0/64 mixed
compute-2-02 (null) 29/35/0/64 mixed
compute-2-03 (null) 55/9/0/64 mixed
compute-2-04 (null) 60/4/0/64 mixed
compute-2-05 (null) 42/22/0/64 mixed
compute-2-06 (null) 53/11/0/64 mixed
compute-2-07 (null) 22/42/0/64 mixed
compute-2-08 (null) 49/15/0/64 mixed
compute-3-01 (null) 98/94/0/192 mixed
compute-3-02 (null) 128/64/0/192 mixed
compute-3-03 (null) 190/2/0/192 mixed
compute-3-04 (null) 148/44/0/192 mixed
compute-3-05 (null) 0/192/0/192 idle
compute-3-06 (null) 0/192/0/192 idle
compute-3-07 (null) 152/40/0/192 mixed
compute-3-08 (null) 0/192/0/192 idle
compute-4-01 (null) 0/128/0/128 idle
compute-4-02 (null) 64/64/0/128 mixed
compute-4-03 (null) 30/98/0/128 mixed
compute-4-05 (null) 4/124/0/128 mixed
compute-4-06 (null) 10/118/0/128 mixed
compute-4-07 (null) 0/128/0/128 idle
compute-4-08 (null) 59/69/0/128 mixed
gpu-3-01 gpu:V100:10(S:0-1),gpumem:no_consume:32G 0/0/80/80 drained
gpu-4-11 gpu:A100:4,gpumem:no_consume:80G 26/38/0/64 mixed-
gpu-4-12 gpu:A100:4,gpumem:no_consume:80G 22/42/0/64 mixed
gpu-4-14 gpu:A100:4,gpumem:no_consume:80G 40/24/0/64 mixed-
gpu-4-15 gpu:A100:4,gpumem:no_consume:80G 20/44/0/64 mixed-
gpu-5-11 gpu:H100:4(S:0-1),gpumem:no_consume:80G 16/112/0/128 mixed-
gpu-5-21 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 32/64/0/96 mixed-
gpu-5-22 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 32/64/0/96 mixed
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 24/72/0/96 mixed-
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 drained
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 26/70/0/96 mixed-
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 32/64/0/96 mixed
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 32/64/0/96 mixed-
gpu-5-28 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 30/66/0/96 mixed-
gpu-5-31 gpu:H200:8(S:0-1),gpumem:no_consume:141G 32/96/0/128 mixed-
gpu-5-32 gpu:H200:8(S:0-1),gpumem:no_consume:141G 32/96/0/128 mixed-
gpu-5-41 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 14/82/0/96 mixed
gpu-5-42 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 14/82/0/96 mixed
gpu-5-43 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 16/80/0/96 mixed
gpu-5-44 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 26/70/0/96 mixed
gpu-6-01 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 76/20/0/96 mixed
gpu-6-02 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed
gpu-6-03 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 36/60/0/96 mixed-
gpu-6-04 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed
gpu-6-05 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-06 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-07 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 6/90/0/96 mixed
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 6/90/0/96 mixed
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 6/90/0/96 mixed-
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 10/86/0/96 mixed
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 10/86/0/96 mixed-
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-14 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 10/86/0/96 mixed-
gpu-6-15 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 drained
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 10/86/0/96 mixed-
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 0/96/0/96 reserved
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 26/86/0/112 mixed
```

## sacct 2746474,2746512,2746467

```
$ sacct -P -j 2746474,2746512,2746467 --format=JobID,JobName%30,Partition,State,ExitCode,Submit,Start,End,Elapsed,MaxRSS,ReqMem,AllocTRES%60,NodeList
JobID|JobName|Partition|State|ExitCode|Submit|Start|End|Elapsed|MaxRSS|ReqMem|AllocTRES|NodeList
2746467|q_raincheck_H2_sep2022|short|TIMEOUT|0:0|2026-12-10T10:24:22|2026-12-10T10:24:43|2026-12-10T10:54:51|00:30:08||16G|billing=1,cpu=1,mem=16G,node=1|compute-3-01
2746467.batch|batch||CANCELLED|0:15|2026-12-10T10:24:43|2026-12-10T10:24:43|2026-12-10T10:54:52|00:30:09|81528K||cpu=1,mem=16G,node=1|compute-3-01
2746474|q_dm_sep2022_imp_rr_solve|short|FAILED|28:0|2026-12-10T10:24:22|2026-12-10T10:33:20|2026-12-10T10:33:32|00:00:12||160G|billing=8,cpu=8,gres/gpu=1,mem=160G,node=1|gpu-4-11
2746474.batch|batch||FAILED|28:0|2026-12-10T10:33:20|2026-12-10T10:33:20|2026-12-10T10:33:32|00:00:12|37760K||cpu=8,gres/gpu=1,mem=160G,node=1|gpu-4-11
2746512|q_rc_aug2021_x2_cn80_i13_n_rr_solve|short|FAILED|6:0|2026-12-10T10:24:22|2026-12-10T10:42:56|2026-12-10T10:42:58|00:00:02||160G|billing=8,cpu=8,gres/gpu=1,mem=160G,node=1|gpu-4-11
2746512.batch|batch||FAILED|6:0|2026-12-10T10:42:56|2026-12-10T10:42:56|2026-12-10T10:42:58|00:00:02|38264K||cpu=8,gres/gpu=1,mem=160G,node=1|gpu-4-11
```

## tail roadflood_2746474.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/roadflood_2746474.out
-rw-rw-r-- 1 mgeldokla mgeldokla 1942 Dec 10 10:33 /home/mgeldokla/mass-flood-watch/roadflood_2746474.out
$ tail -n 80 /home/mgeldokla/mass-flood-watch/roadflood_2746474.out
ERROR: Unable to locate a modulefile for '{miniconda3/25.1.1/24g7bpu <L>}'
ERROR: Unable to locate a modulefile for '{cuda/12.9.0/b3yzg3f <L>}'
ERROR: Unable to locate a modulefile for '{cuda/12.9.0/b3yzg3f <L>}'
Thu Dec 10 10:33:22 2026       
+-----------------------------------------------------------------------------------------+
| NVIDIA-SMI 595.91.07              Driver Version: 595.91.07      CUDA Version: 13.2     |
+-----------------------------------------+------------------------+----------------------+
| GPU  Name                 Persistence-M | Bus-Id          Disp.A | Volatile Uncorr. ECC |
| Fan  Temp   Perf          Pwr:Usage/Cap |           Memory-Usage | GPU-Util  Compute M. |
|                                         |                        |               MIG M. |
|=========================================+========================+======================|
|   0  NVIDIA A100-SXM4-80GB          Off |   00000000:C1:00.0 Off |                    0 |
| N/A   32C    P0             58W /  500W |       0MiB /  81920MiB |      0%      Default |
|                                         |                        |             Disabled |
+-----------------------------------------+------------------------+----------------------+

+-----------------------------------------------------------------------------------------+
| Processes:                                                                              |
|  GPU   GI   CI              PID   Type   Process name                        GPU Memory |
|        ID   ID                                                               Usage      |
|=========================================================================================|
|  No running processes found                                                             |
+-----------------------------------------------------------------------------------------+
== net check
https://huggingface.co 000
```
