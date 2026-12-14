# Turing diagnostics: ga1b_diag3a

2026-12-14T20:58:26Z on compute-2-07.int.turing.wpi.edu, job 2782067, repo e66aef52a9

## disk and quota

```
$ df -h /home/mgeldokla /home/mgeldokla/scratch /home/mgeldokla/scratch/lisflood
Filesystem                                                                                                                                                        Size  Used Avail Use% Mounted on
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/home/1c0b431a-0173-438f-85b5-1dfe3ac805cc     1.8P  1.2P  588T  68% /home
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  588T  68% /scratch
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  588T  68% /scratch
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
22G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_a_m1114z
23G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_a_m1112z
25G	/home/mgeldokla/scratch/lisflood/loso_v1
26G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_a_m1106z
27G	/home/mgeldokla/scratch/lisflood/run_sep2021_proto_d3_sep2021_t2
27G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_d3_sep2023_20m
27G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_d3_sep2023_p
27G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_d3_sep2023_t2
28G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_fg_L1_0p5m
29G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121418_m0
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
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121418_m0/results/res-0378.Qx': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121418_m0/results/res-0379.wd': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121418_m0/results/res-0377.Qy': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121418_m0/results/res-0378.Qy': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121418_m0/results/res-0378.elev': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121418_m0/results/res-0379.Qy': No such file or directory
8.9T	/home/mgeldokla/scratch/lisflood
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
short* up 1-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
short* up 1-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
short* up 1-00:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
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
quick up 12:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
quick up 12:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
quick up 12:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
quick up 12:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
quick up 12:00:00 30 (null) 64+ 512000+
quick up 12:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
research up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
research up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
research up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
research up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
research up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
research up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
research up infinite 24 (null) 64+ 512000+
scavenger up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
scavenger up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
scavenger up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
scavenger up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
scavenger up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
scavenger up infinite 8 gpu:A30:4(S:0-1),gpumem:no_consume:24G 96 244140
scavenger up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
scavenger up infinite 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
scavenger up infinite 31 (null) 64+ 512000+
scavenger up infinite 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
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
2781653_[144-149%12] q_loso1c_r6 long PENDING 0:00 8:00:00 (JobArrayTaskLimit) N/A
2781654_[150-174%12] q_loso1c_r7 long PENDING 0:00 8:00:00 (Dependency) N/A
2781771_[175-199%12] q_loso1c_r8 long PENDING 0:00 8:00:00 (Dependency) N/A
2781653_143 q_loso1c_r6 long RUNNING 0:45 8:00:00 compute-4-06 N/A
2781653_142 q_loso1c_r6 long RUNNING 2:47 8:00:00 compute-4-02 N/A
2781653_141 q_loso1c_r6 long RUNNING 3:48 8:00:00 compute-2-07 N/A
2781653_139 q_loso1c_r6 long RUNNING 4:48 8:00:00 compute-2-08 N/A
2781653_140 q_loso1c_r6 long RUNNING 4:48 8:00:00 compute-2-07 N/A
2781653_138 q_loso1c_r6 long RUNNING 6:19 8:00:00 compute-2-03 N/A
2781653_137 q_loso1c_r6 long RUNNING 7:20 8:00:00 compute-2-03 N/A
2781653_125 q_loso1c_r6 long RUNNING 16:57 8:00:00 compute-2-06 N/A
2781653_126 q_loso1c_r6 long RUNNING 16:57 8:00:00 compute-2-01 N/A
2781653_127 q_loso1c_r6 long RUNNING 16:57 8:00:00 compute-2-01 N/A
2781653_128 q_loso1c_r6 long RUNNING 16:57 8:00:00 compute-2-02 N/A
2781653_129 q_loso1c_r6 long RUNNING 16:57 8:00:00 compute-2-02 N/A
2782063_12 q_cv1c_task long RUNNING 1:46 1-00:00:00 compute-4-06 N/A
2781772 q_loso1c_collect short PENDING 0:00 1:00:00 (Dependency) N/A
2781856_[1-7] q_fcd3_forecast_d3_2026121418 short PENDING 0:00 3:00:00 (Priority) gres/gpu:1
2781857_7 q_fcd3_forecast_d3_2026121418_post short PENDING 0:00 8:00:00 (Dependency) N/A
2781857_6 q_fcd3_forecast_d3_2026121418_post short PENDING 0:00 8:00:00 (Dependency) N/A
2781857_5 q_fcd3_forecast_d3_2026121418_post short PENDING 0:00 8:00:00 (Dependency) N/A
2781857_4 q_fcd3_forecast_d3_2026121418_post short PENDING 0:00 8:00:00 (Dependency) N/A
2781857_3 q_fcd3_forecast_d3_2026121418_post short PENDING 0:00 8:00:00 (Dependency) N/A
2781857_2 q_fcd3_forecast_d3_2026121418_post short PENDING 0:00 8:00:00 (Dependency) N/A
2781857_1 q_fcd3_forecast_d3_2026121418_post short PENDING 0:00 8:00:00 (Dependency) N/A
2781857_0 q_fcd3_forecast_d3_2026121418_post short PENDING 0:00 8:00:00 (Dependency) N/A
2782062 flood_queue short PENDING 0:00 45:00 (BeginTime) N/A
2782066 q_audit1_collect short PENDING 0:00 1:00:00 (Dependency) N/A
2782064 q_cv1c_collect short PENDING 0:00 1:00:00 (Dependency) N/A
2781856_0 q_fcd3_forecast_d3_2026121418 short RUNNING 24:34 3:00:00 gpu-4-15 gres/gpu:1
2782065 q_audit1_relabel short RUNNING 1:46 4:00:00 compute-2-07 N/A
2782067 q_ga1b_diag3a short RUNNING 1:46 30:00 compute-2-07 N/A
2782068 q_ga1b_diag3b short RUNNING 1:46 30:00 compute-2-07 N/A
2782069 q_ga1b_diag3c short RUNNING 1:46 30:00 compute-2-08 N/A
array tasks expanded: 93, job records: 34
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2781653 long      mgeldokl      59950          0        593      59251          6        100
        2781654 long      mgeldokl      59950          0        593      59251          6        100
        2781771 long      mgeldokl      59800          0        444      59251          6        100
        2781772 short     mgeldokl      60700          0        444      59251          5       1000
        2781856 short     mgeldokl      60550          0        293      59251          6       1000
        2781857 short     mgeldokl      60550          0        293      59251          6       1000
        2781858 short     mgeldokl      60550          0        293      59251          6       1000
        2781859 short     mgeldokl      60550          0        293      59251          6       1000
        2781860 short     mgeldokl      60550          0        293      59251          6       1000
        2781861 short     mgeldokl      60550          0        293      59251          6       1000
        2781862 short     mgeldokl      60550          0        293      59251          6       1000
        2781863 short     mgeldokl      60550          0        293      59251          6       1000
        2781864 short     mgeldokl      60550          0        293      59251          6       1000
        2782062 short     mgeldokl      60256          0          0      59251          5       1000
        2782064 short     mgeldokl      60256          0          0      59251          5       1000
        2782066 short     mgeldokl      60256          0          0      59251          5       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G mixed
      1 gpu-4-14 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G drained
      3 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G mixed-
      7 aswin-02 EPYC-7543 (null) reserved
      3 compute-2-04 EPYC-7543,AMD (null) allocated
      5 compute-2-01 EPYC-7543,AMD (null) mixed
      3 compute-3-06 EPYC-9654,AMD (null) allocated
      5 compute-3-01 EPYC-9654,AMD (null) mixed-
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G mixed-
      1 gpu-5-32 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G drained
      1 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G draining
      1 compute-4-03 Intel,6767P (null) allocated
      6 compute-4-01 Intel,6767P (null) mixed
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G reserved
      4 gpu-5-41 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G draining
      8 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed-
      2 gpu-6-04 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G allocated
      1 gpu-6-17 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G drained
      6 gpu-6-05 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed
     11 gpu-6-01 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed-
      1 gpu-3-01 V100 gpu:V100:10(S:0-1),gpumem:no_consume:32G drained*
      1 $ sinfo -N -p short -o %N %f %G %T --noheader
$ squeue -p short -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2589697 zhuang5 158947 N/A Dependency
2735815_5 egsmith 79586 gres/gpu:1 Dependency
2735815_4 egsmith 79586 gres/gpu:1 Dependency
2735815_3 egsmith 79586 gres/gpu:1 Dependency
2735815_2 egsmith 79586 gres/gpu:1 Dependency
2735815_1 egsmith 79586 gres/gpu:1 Dependency
2735815_0 egsmith 79586 gres/gpu:1 Dependency
2735814_[0-5%2] egsmith 79586 gres/gpu:1 Dependency
2781339 spande 71241 N/A Priority
2774268_[0-5%6] egsmith 65639 gres/gpu:1 Dependency
2774269_[0-5%6] egsmith 65638 gres/gpu:1 Dependency
2778062_[17-21%8] mttimko 63576 N/A JobArrayTaskLimit
2781453 mataeikachooei 62813 gres/gpu:1 Priority
2781452 mataeikachooei 62813 gres/gpu:1 Priority
2781451 mataeikachooei 62813 gres/gpu:1 Priority
2781450 mataeikachooei 62813 gres/gpu:1 Priority
2781449 mataeikachooei 62813 gres/gpu:1 Priority
2781448 mataeikachooei 62813 gres/gpu:1 Priority
2781471 mataeikachooei 62813 gres/gpu:1 Priority
2781470 mataeikachooei 62813 gres/gpu:1 Priority
2781469 mataeikachooei 62813 gres/gpu:1 Priority
2781468 mataeikachooei 62813 gres/gpu:1 Priority
2781467 mataeikachooei 62813 gres/gpu:1 Priority
2781463 mataeikachooei 62813 gres/gpu:1 Priority
2781462 mataeikachooei 62813 gres/gpu:1 Priority
2781461 mataeikachooei 62813 gres/gpu:1 Priority
2781460 mataeikachooei 62813 gres/gpu:1 Priority
2781459 mataeikachooei 62813 gres/gpu:1 Priority
2781458 mataeikachooei 62813 gres/gpu:1 Priority
2781457 mataeikachooei 62813 gres/gpu:1 Priority
2781456 mataeikachooei 62813 gres/gpu:1 Priority
2781455 mataeikachooei 62813 gres/gpu:1 Priority
2781454 mataeikachooei 62813 gres/gpu:1 Priority
2781427 mataeikachooei 62812 gres/gpu:1 Priority
2781426 mataeikachooei 62812 gres/gpu:1 Priority
2781425 mataeikachooei 62812 gres/gpu:1 Priority
2781424 mataeikachooei 62812 gres/gpu:1 Priority
2781423 mataeikachooei 62812 gres/gpu:1 Priority
2781422 mataeikachooei 62812 gres/gpu:1 Priority
2781421 mataeikachooei 62812 gres/gpu:1 Priority
2781420 mataeikachooei 62812 gres/gpu:1 Priority
2781419 mataeikachooei 62812 gres/gpu:1 Priority
2781418 mataeikachooei 62812 gres/gpu:1 Priority
2781417 mataeikachooei 62812 gres/gpu:1 Priority
2781416 mataeikachooei 62812 gres/gpu:1 Priority
2781415 mataeikachooei 62812 gres/gpu:1 Priority
2781414 mataeikachooei 62812 gres/gpu:1 Priority
2781413 mataeikachooei 62812 gres/gpu:1 Priority
2781412 mataeikachooei 62812 gres/gpu:1 Priority
2781411 mataeikachooei 62812 gres/gpu:1 Priority
2781553 mataeikachooei 62663 gres/gpu:1 Priority
2781552 mataeikachooei 62663 gres/gpu:1 Priority
2781551 mataeikachooei 62663 gres/gpu:1 Priority
2781550 mataeikachooei 62663 gres/gpu:1 Priority
2781549 mataeikachooei 62663 gres/gpu:1 Priority
2781772 mgeldokla 60700 N/A Dependency
2781856_[1-7] mgeldokla 60550 gres/gpu:1 Priority
2781857_7 mgeldokla 60550 N/A Dependency
2781857_6 mgeldokla 60550 N/A Dependency
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2768836 mttimko 83123 N/A Dependency
2755315 egsmith 81652 gres/gpu:V100:1 ReqNodeNotAvail, UnavailableNodes:gpu-3-01
2781712 mttimko 59664 N/A BeginTime
2734654 qli7 47878 gres/gpu:H200:1 Nodes required for job are DOWN, DRAINED or reserved for jobs in higher priority partitions
2782045 kle6 15308 N/A Dependency
2781739 dsingh1 14415 gres/gpu:1,gres/gpumem:24G Dependency
2781633 dsingh1 5563 gres/gpu:1,gres/gpumem:16G None
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
     24 N/A compute-3-05
     13 N/A compute-3-06
     12 N/A gpu-5-21
     12 N/A compute-3-04
      9 N/A gpu-6-18
      9 N/A compute-3-03
      8 N/A gpu-6-05
      8 N/A gpu-5-24
      8 N/A compute-3-07
      7 N/A gpu-6-20
      7 N/A gpu-6-19
      7 N/A gpu-5-28
      6 N/A gpu-5-43
      6 N/A gpu-5-26
      6 N/A gpu-5-23
      6 N/A gpu-5-22
      6 N/A compute-2-08
      6 N/A compute-2-07
      5 N/A gpu-5-27
      5 N/A compute-3-08
      5 N/A compute-3-01
      5 N/A compute-2-04
      4 gres/gpu:1 gpu-5-44
      4 gres/gpu:1 gpu-5-27
      4 gres/gpu:1 gpu-4-12
      4 N/A gpu-6-04
      4 N/A compute-4-08
      4 N/A compute-3-02
      3 gres/gpu:1 gpu-5-23
      3 gres/gpu:1 gpu-5-22
$ sinfo -p short -N -o %N %G %C %T --noheader
aswin-02 (null) 0/64/0/64 reserved
aswin-03 (null) 0/64/0/64 reserved
aswin-04 (null) 0/64/0/64 reserved
aswin-05 (null) 0/64/0/64 reserved
aswin-06 (null) 0/64/0/64 reserved
aswin-07 (null) 0/64/0/64 reserved
aswin-08 (null) 0/64/0/64 reserved
compute-2-01 (null) 62/2/0/64 mixed
compute-2-02 (null) 52/12/0/64 mixed
compute-2-03 (null) 52/12/0/64 mixed
compute-2-04 (null) 64/0/0/64 allocated
compute-2-05 (null) 64/0/0/64 allocated
compute-2-06 (null) 57/7/0/64 mixed
compute-2-07 (null) 64/0/0/64 allocated
compute-2-08 (null) 63/1/0/64 mixed
compute-3-01 (null) 185/7/0/192 mixed-
compute-3-02 (null) 184/8/0/192 mixed-
compute-3-03 (null) 184/8/0/192 mixed-
compute-3-04 (null) 188/4/0/192 mixed-
compute-3-05 (null) 189/3/0/192 mixed-
compute-3-06 (null) 192/0/0/192 allocated
compute-3-07 (null) 192/0/0/192 allocated
compute-3-08 (null) 192/0/0/192 allocated
compute-4-01 (null) 50/78/0/128 mixed
compute-4-02 (null) 113/15/0/128 mixed
compute-4-03 (null) 128/0/0/128 allocated
compute-4-05 (null) 64/64/0/128 mixed
compute-4-06 (null) 126/2/0/128 mixed
compute-4-07 (null) 108/20/0/128 mixed
compute-4-08 (null) 99/29/0/128 mixed
gpu-3-01 gpu:V100:10(S:0-1),gpumem:no_consume:32G 0/0/80/80 drained*
gpu-4-11 gpu:A100:4,gpumem:no_consume:80G 53/11/0/64 mixed-
gpu-4-12 gpu:A100:4,gpumem:no_consume:80G 56/8/0/64 mixed-
gpu-4-14 gpu:A100:4,gpumem:no_consume:80G 0/0/64/64 drained
gpu-4-15 gpu:A100:4,gpumem:no_consume:80G 58/6/0/64 mixed-
gpu-5-11 gpu:H100:4(S:0-1),gpumem:no_consume:80G 120/8/0/128 mixed-
gpu-5-21 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 68/28/0/96 mixed-
gpu-5-22 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 62/34/0/96 mixed-
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 60/36/0/96 mixed-
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 64/32/0/96 mixed-
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 72/24/0/96 mixed-
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 60/36/0/96 mixed-
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 86/10/0/96 mixed-
gpu-5-28 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 62/34/0/96 mixed-
gpu-5-31 gpu:H200:8(S:0-1),gpumem:no_consume:141G 32/0/96/128 draining
gpu-5-32 gpu:H200:8(S:0-1),gpumem:no_consume:141G 0/0/128/128 drained
gpu-5-41 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 28/0/68/96 draining
gpu-5-42 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 42/0/54/96 draining
gpu-5-43 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 52/0/44/96 draining
gpu-5-44 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 32/0/64/96 draining
gpu-6-01 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 72/24/0/96 mixed-
gpu-6-02 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 72/24/0/96 mixed-
gpu-6-03 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 72/24/0/96 mixed-
gpu-6-04 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96/0/0/96 allocated
gpu-6-05 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 80/16/0/96 mixed
gpu-6-06 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96/0/0/96 allocated
gpu-6-07 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 80/16/0/96 mixed
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 88/8/0/96 mixed
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 76/20/0/96 mixed-
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 76/20/0/96 mixed-
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 76/20/0/96 mixed-
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 70/26/0/96 mixed-
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 80/16/0/96 mixed
gpu-6-14 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 76/20/0/96 mixed-
gpu-6-15 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 24/72/0/96 mixed
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 66/30/0/96 mixed-
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 drained
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 68/28/0/96 mixed
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 64/32/0/96 mixed-
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 60/36/0/96 mixed-
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 0/96/0/96 reserved
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 52/60/0/112 mixed
```

## sacct 2780685

```
$ sacct -P -j 2780685 --format=JobID,JobName%30,Partition,State,ExitCode,Submit,Start,End,Elapsed,MaxRSS,ReqMem,AllocTRES%60,NodeList
JobID|JobName|Partition|State|ExitCode|Submit|Start|End|Elapsed|MaxRSS|ReqMem|AllocTRES|NodeList
2780685_0|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:16:27|2026-12-14T13:43:31|00:27:04||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-07
2780685_0.batch|batch||COMPLETED|0:0|2026-12-14T13:16:27|2026-12-14T13:16:27|2026-12-14T13:43:31|00:27:04|9252964K||cpu=16,mem=64G,node=1|compute-2-07
2780685_1|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:16:27|2026-12-14T13:36:17|00:19:50||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-06
2780685_1.batch|batch||COMPLETED|0:0|2026-12-14T13:16:27|2026-12-14T13:16:27|2026-12-14T13:36:17|00:19:50|2955012K||cpu=16,mem=64G,node=1|compute-2-06
2780685_2|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:16:27|2026-12-14T13:29:12|00:12:45||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-08
2780685_2.batch|batch||COMPLETED|0:0|2026-12-14T13:16:27|2026-12-14T13:16:27|2026-12-14T13:29:12|00:12:45|2607160K||cpu=16,mem=64G,node=1|compute-4-08
2780685_3|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:16:27|2026-12-14T13:39:21|00:22:54||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-08
2780685_3.batch|batch||COMPLETED|0:0|2026-12-14T13:16:27|2026-12-14T13:16:27|2026-12-14T13:39:21|00:22:54|4146972K||cpu=16,mem=64G,node=1|compute-4-08
2780685_4|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:16:27|2026-12-14T13:30:08|00:13:41||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-08
2780685_4.batch|batch||COMPLETED|0:0|2026-12-14T13:16:27|2026-12-14T13:16:27|2026-12-14T13:30:08|00:13:41|2817528K||cpu=16,mem=64G,node=1|compute-4-08
2780685_5|q_ga1b_runs|long|FAILED|1:0|2026-12-14T13:16:04|2026-12-14T13:16:27|2026-12-14T13:17:51|00:01:24||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-08
2780685_5.batch|batch||FAILED|1:0|2026-12-14T13:16:27|2026-12-14T13:16:27|2026-12-14T13:17:51|00:01:24|404488K||cpu=16,mem=64G,node=1|compute-4-08
2780685_6|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:16:27|2026-12-14T13:29:53|00:13:26||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-08
2780685_6.batch|batch||COMPLETED|0:0|2026-12-14T13:16:27|2026-12-14T13:16:27|2026-12-14T13:29:53|00:13:26|2412304K||cpu=16,mem=64G,node=1|compute-4-08
2780685_7|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:16:27|2026-12-14T13:31:28|00:15:01||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-06
2780685_7.batch|batch||COMPLETED|0:0|2026-12-14T13:16:27|2026-12-14T13:16:27|2026-12-14T13:31:28|00:15:01|2863364K||cpu=16,mem=64G,node=1|compute-3-06
2780685_8|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:16:27|2026-12-14T13:34:47|00:18:20||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2780685_8.batch|batch||COMPLETED|0:0|2026-12-14T13:16:27|2026-12-14T13:16:27|2026-12-14T13:34:47|00:18:20|2494264K||cpu=16,mem=64G,node=1|compute-3-05
2780685_9|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:16:27|2026-12-14T13:50:40|00:34:13||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2780685_9.batch|batch||COMPLETED|0:0|2026-12-14T13:16:27|2026-12-14T13:16:27|2026-12-14T13:50:40|00:34:13|2431444K||cpu=16,mem=64G,node=1|compute-3-05
2780685_10|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:16:27|2026-12-14T13:38:18|00:21:51||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2780685_10.batch|batch||COMPLETED|0:0|2026-12-14T13:16:27|2026-12-14T13:16:27|2026-12-14T13:38:18|00:21:51|3341164K||cpu=16,mem=64G,node=1|compute-3-05
2780685_11|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:16:27|2026-12-14T13:34:25|00:17:58||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2780685_11.batch|batch||COMPLETED|0:0|2026-12-14T13:16:27|2026-12-14T13:16:27|2026-12-14T13:34:25|00:17:58|2430268K||cpu=16,mem=64G,node=1|compute-3-05
2780685_12|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:17:57|2026-12-14T13:40:40|00:22:43||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2780685_12.batch|batch||COMPLETED|0:0|2026-12-14T13:17:57|2026-12-14T13:17:57|2026-12-14T13:40:40|00:22:43|2415296K||cpu=16,mem=64G,node=1|compute-3-05
2780685_13|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:29:30|2026-12-14T13:42:48|00:13:18||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2780685_13.batch|batch||COMPLETED|0:0|2026-12-14T13:29:30|2026-12-14T13:29:30|2026-12-14T13:42:48|00:13:18|2801188K||cpu=16,mem=64G,node=1|compute-3-05
2780685_14|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:30:00|2026-12-14T13:42:06|00:12:06||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-08
2780685_14.batch|batch||COMPLETED|0:0|2026-12-14T13:30:00|2026-12-14T13:30:00|2026-12-14T13:42:06|00:12:06|2403388K||cpu=16,mem=64G,node=1|compute-4-08
2780685_15|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:30:30|2026-12-14T13:43:17|00:12:47||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-08
2780685_15.batch|batch||COMPLETED|0:0|2026-12-14T13:30:30|2026-12-14T13:30:30|2026-12-14T13:43:17|00:12:47|2396888K||cpu=16,mem=64G,node=1|compute-4-08
2780685_16|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:31:30|2026-12-14T13:46:07|00:14:37||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-06
2780685_16.batch|batch||COMPLETED|0:0|2026-12-14T13:31:30|2026-12-14T13:31:30|2026-12-14T13:46:07|00:14:37|2464776K||cpu=16,mem=64G,node=1|compute-3-06
2780685_17|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:34:31|2026-12-14T13:45:30|00:10:59||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2780685_17.batch|batch||COMPLETED|0:0|2026-12-14T13:34:31|2026-12-14T13:34:31|2026-12-14T13:45:30|00:10:59|2411208K||cpu=16,mem=64G,node=1|compute-3-05
2780685_18|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:35:01|2026-12-14T13:47:34|00:12:33||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2780685_18.batch|batch||COMPLETED|0:0|2026-12-14T13:35:01|2026-12-14T13:35:01|2026-12-14T13:47:34|00:12:33|2394660K||cpu=16,mem=64G,node=1|compute-3-05
2780685_19|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:36:31|2026-12-14T13:55:41|00:19:10||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-06
2780685_19.batch|batch||COMPLETED|0:0|2026-12-14T13:36:31|2026-12-14T13:36:31|2026-12-14T13:55:41|00:19:10|2432248K||cpu=16,mem=64G,node=1|compute-2-06
2780685_20|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:38:32|2026-12-14T13:58:16|00:19:44||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2780685_20.batch|batch||COMPLETED|0:0|2026-12-14T13:38:32|2026-12-14T13:38:32|2026-12-14T13:58:16|00:19:44|2444860K||cpu=16,mem=64G,node=1|compute-3-05
2780685_21|q_ga1b_runs|long|FAILED|1:0|2026-12-14T13:16:04|2026-12-14T13:39:32|2026-12-14T13:39:43|00:00:11||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-08
2780685_21.batch|batch||FAILED|1:0|2026-12-14T13:39:32|2026-12-14T13:39:32|2026-12-14T13:39:43|00:00:11|393088K||cpu=16,mem=64G,node=1|compute-4-08
2780685_22|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:40:02|2026-12-14T13:50:59|00:10:57||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-08
2780685_22.batch|batch||COMPLETED|0:0|2026-12-14T13:40:02|2026-12-14T13:40:02|2026-12-14T13:50:59|00:10:57|2396972K||cpu=16,mem=64G,node=1|compute-4-08
2780685_23|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:41:02|2026-12-14T14:00:32|00:19:30||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2780685_23.batch|batch||COMPLETED|0:0|2026-12-14T13:41:02|2026-12-14T13:41:02|2026-12-14T14:00:32|00:19:30|2403844K||cpu=16,mem=64G,node=1|compute-3-05
2780685_24|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:42:33|2026-12-14T13:58:27|00:15:54||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-08
2780685_24.batch|batch||COMPLETED|0:0|2026-12-14T13:42:33|2026-12-14T13:42:33|2026-12-14T13:58:27|00:15:54|2973792K||cpu=16,mem=64G,node=1|compute-4-08
2780685_25|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:43:03|2026-12-14T13:54:42|00:11:39||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2780685_25.batch|batch||COMPLETED|0:0|2026-12-14T13:43:03|2026-12-14T13:43:03|2026-12-14T13:54:42|00:11:39|2425008K||cpu=16,mem=64G,node=1|compute-3-05
2780685_26|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:43:33|2026-12-14T13:58:28|00:14:55||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-07
2780685_26.batch|batch||COMPLETED|0:0|2026-12-14T13:43:33|2026-12-14T13:43:33|2026-12-14T13:58:28|00:14:55|2464392K||cpu=16,mem=64G,node=1|compute-2-07
2780685_27|q_ga1b_runs|long|COMPLETED|0:0|2026-12-14T13:16:04|2026-12-14T13:43:33|2026-12-14T13:54:29|00:10:56||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-08
2780685_27.batch|batch||COMPLETED|0:0|2026-12-14T13:43:33|2026-12-14T13:43:33|2026-12-14T13:54:29|00:10:56|2396900K||cpu=16,mem=64G,node=1|compute-4-08
```

## tail inlets_2780685_0.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2780685_0.out
-rw-r--r-- 1 mgeldokla mgeldokla 8447 Dec 14 13:43 /home/mgeldokla/mass-flood-watch/inlets_2780685_0.out
$ tail -n 25 /home/mgeldokla/mass-flood-watch/inlets_2780685_0.out
  "0.01": 0.25316455696202533,
  "0.02": 0.35443037974683544,
  "0.03": 0.3924050632911392,
  "0.05": 0.5291139240506328,
  "0.1": 0.6962025316455697
 },
 "pr_auc": {
  "seg": 0.1933309746710032,
  "seg_chance": 0.024878907970057245,
  "site": 0.29887100871351086,
  "site_chance": 0.017524401064773737
 }
}
40M	/home/mgeldokla/scratch/lisflood/ga_v1/work_ga1_sep2023_leominster_20m_base/run_sep2023_proto_ga1_sep2023_leominster_20m_base/out
total 99
drwxr-xr-x  3 mgeldokla mgeldokla     8 Dec 14 13:43 .
drwxr-xr-x 54 mgeldokla mgeldokla    52 Dec 14 13:43 ..
-rw-r--r--  1 mgeldokla mgeldokla     3 Dec 14 13:43 DONE
-rw-r--r--  1 mgeldokla mgeldokla  4384 Dec 14 13:43 flood_meta.json
drwxr-xr-x  3 mgeldokla mgeldokla    11 Dec 14 13:43 full
-rw-r--r--  1 mgeldokla mgeldokla 12601 Dec 14 13:42 gauge_windows.npz
-rw-r--r--  1 mgeldokla mgeldokla 37309 Dec 14 13:42 points.json
-rw-r--r--  1 mgeldokla mgeldokla  2779 Dec 14 13:42 score.json
-rw-r--r--  1 mgeldokla mgeldokla 36646 Dec 14 13:43 score_v2.json
-rw-r--r--  1 mgeldokla mgeldokla  5660 Dec 14 13:41 w9_tail.txt
```

## tail inlets_2780685_1.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2780685_1.out
-rw-r--r-- 1 mgeldokla mgeldokla 3241 Dec 14 13:36 /home/mgeldokla/mass-flood-watch/inlets_2780685_1.out
$ tail -n 25 /home/mgeldokla/mass-flood-watch/inlets_2780685_1.out
  "0.01": 0.25,
  "0.02": 0.25,
  "0.03": 0.25,
  "0.05": 0.25,
  "0.1": 0.5
 },
 "pr_auc": {
  "seg": 0.03021616992552053,
  "seg_chance": 0.0020717131474103584,
  "site": 0.08527413405360577,
  "site_chance": 0.0006383657835939994
 }
}
35M	/home/mgeldokla/scratch/lisflood/ga_v1/work_ga1_jul2021_worcester_20m_base/run_jul2021_proto_ga1_jul2021_worcester_20m_base/out
total 34
drwxr-xr-x  3 mgeldokla mgeldokla     8 Dec 14 13:36 .
drwxr-xr-x 40 mgeldokla mgeldokla    38 Dec 14 13:35 ..
-rw-r--r--  1 mgeldokla mgeldokla     3 Dec 14 13:36 DONE
-rw-r--r--  1 mgeldokla mgeldokla  3419 Dec 14 13:36 flood_meta.json
drwxr-xr-x  3 mgeldokla mgeldokla    11 Dec 14 13:36 full
-rw-r--r--  1 mgeldokla mgeldokla  3763 Dec 14 13:35 gauge_windows.npz
-rw-r--r--  1 mgeldokla mgeldokla  5643 Dec 14 13:35 points.json
-rw-r--r--  1 mgeldokla mgeldokla  1597 Dec 14 13:35 score.json
-rw-r--r--  1 mgeldokla mgeldokla 12640 Dec 14 13:36 score_v2.json
-rw-r--r--  1 mgeldokla mgeldokla  5618 Dec 14 13:34 w9_tail.txt
```

## tail inlets_2780685_2.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2780685_2.out
-rw-r--r-- 1 mgeldokla mgeldokla 3215 Dec 14 13:29 /home/mgeldokla/mass-flood-watch/inlets_2780685_2.out
$ tail -n 25 /home/mgeldokla/mass-flood-watch/inlets_2780685_2.out
  "0.01": 0.2,
  "0.02": 0.2,
  "0.03": 0.2,
  "0.05": 0.2,
  "0.1": 0.6
 },
 "pr_auc": {
  "seg": 0.0149292402978929,
  "seg_chance": 0.0029079159935379646,
  "site": 0.018111286872050908,
  "site_chance": 0.0016175994823681655
 }
}
35M	/home/mgeldokla/scratch/lisflood/ga_v1/work_ga1_sep2018_fitchburg_20m_base/run_sep2018_proto_ga1_sep2018_fitchburg_20m_base/out
total 28
drwxr-xr-x  3 mgeldokla mgeldokla     8 Dec 14 13:29 .
drwxr-xr-x 28 mgeldokla mgeldokla    26 Dec 14 13:18 ..
-rw-r--r--  1 mgeldokla mgeldokla     3 Dec 14 13:29 DONE
-rw-r--r--  1 mgeldokla mgeldokla  3291 Dec 14 13:29 flood_meta.json
drwxr-xr-x  3 mgeldokla mgeldokla    11 Dec 14 13:29 full
-rw-r--r--  1 mgeldokla mgeldokla   297 Dec 14 13:28 gauge_windows.npz
-rw-r--r--  1 mgeldokla mgeldokla  4404 Dec 14 13:28 points.json
-rw-r--r--  1 mgeldokla mgeldokla   616 Dec 14 13:28 score.json
-rw-r--r--  1 mgeldokla mgeldokla 12709 Dec 14 13:29 score_v2.json
-rw-r--r--  1 mgeldokla mgeldokla  5578 Dec 14 13:28 w9_tail.txt
```

## tail inlets_2780685_3.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2780685_3.out
-rw-r--r-- 1 mgeldokla mgeldokla 3360 Dec 14 13:39 /home/mgeldokla/mass-flood-watch/inlets_2780685_3.out
$ tail -n 25 /home/mgeldokla/mass-flood-watch/inlets_2780685_3.out
  "0.01": 0.26582278481012656,
  "0.02": 0.35443037974683544,
  "0.03": 0.4050632911392405,
  "0.05": 0.4810126582278481,
  "0.1": 0.6708860759493671
 },
 "pr_auc": {
  "seg": 0.2031285196699233,
  "seg_chance": 0.024878907970057245,
  "site": 0.3047421994542083,
  "site_chance": 0.017524401064773737
 }
}
40M	/home/mgeldokla/scratch/lisflood/ga_v1/work_ga1_sep2023_leominster_20m_ga/run_sep2023_proto_ga1_sep2023_leominster_20m_ga/out
total 101
drwxr-xr-x  3 mgeldokla mgeldokla     8 Dec 14 13:39 .
drwxr-xr-x 44 mgeldokla mgeldokla    42 Dec 14 13:38 ..
-rw-r--r--  1 mgeldokla mgeldokla     3 Dec 14 13:39 DONE
-rw-r--r--  1 mgeldokla mgeldokla  4537 Dec 14 13:39 flood_meta.json
drwxr-xr-x  3 mgeldokla mgeldokla    11 Dec 14 13:39 full
-rw-r--r--  1 mgeldokla mgeldokla 13891 Dec 14 13:38 gauge_windows.npz
-rw-r--r--  1 mgeldokla mgeldokla 37407 Dec 14 13:38 points.json
-rw-r--r--  1 mgeldokla mgeldokla  2782 Dec 14 13:38 score.json
-rw-r--r--  1 mgeldokla mgeldokla 36678 Dec 14 13:39 score_v2.json
-rw-r--r--  1 mgeldokla mgeldokla  5639 Dec 14 13:37 w9_tail.txt
```

## tail inlets_2780685_4.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2780685_4.out
-rw-r--r-- 1 mgeldokla mgeldokla 3324 Dec 14 13:30 /home/mgeldokla/mass-flood-watch/inlets_2780685_4.out
$ tail -n 25 /home/mgeldokla/mass-flood-watch/inlets_2780685_4.out
  "0.01": 0.3333333333333333,
  "0.02": 0.5,
  "0.03": 0.5666666666666667,
  "0.05": 0.6666666666666666,
  "0.1": 0.8333333333333334
 },
 "pr_auc": {
  "seg": 0.11595492228433424,
  "seg_chance": 0.0029185150595377072,
  "site": 0.15507252787568995,
  "site_chance": 0.0014030164854437039
 }
}
39M	/home/mgeldokla/scratch/lisflood/ga_v1/work_ga1_aug2021_worcester_20m_ga/run_aug2021_proto_ga1_aug2021_worcester_20m_ga/out
total 49
drwxr-xr-x  3 mgeldokla mgeldokla     8 Dec 14 13:30 .
drwxr-xr-x 32 mgeldokla mgeldokla    30 Dec 14 13:30 ..
-rw-r--r--  1 mgeldokla mgeldokla     3 Dec 14 13:30 DONE
-rw-r--r--  1 mgeldokla mgeldokla  3565 Dec 14 13:30 flood_meta.json
drwxr-xr-x  3 mgeldokla mgeldokla    11 Dec 14 13:30 full
-rw-r--r--  1 mgeldokla mgeldokla 14503 Dec 14 13:29 gauge_windows.npz
-rw-r--r--  1 mgeldokla mgeldokla  6089 Dec 14 13:29 points.json
-rw-r--r--  1 mgeldokla mgeldokla  3544 Dec 14 13:29 score.json
-rw-r--r--  1 mgeldokla mgeldokla 15141 Dec 14 13:30 score_v2.json
-rw-r--r--  1 mgeldokla mgeldokla  5650 Dec 14 13:28 w9_tail.txt
```

## tail inlets_2780685_5.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2780685_5.out
-rw-r--r-- 1 mgeldokla mgeldokla 3269 Dec 14 13:17 /home/mgeldokla/mass-flood-watch/inlets_2780685_5.out
$ tail -n 25 /home/mgeldokla/mass-flood-watch/inlets_2780685_5.out
RES=20
RESULTS_ROOT=ga_v1
STORM=aug2023
CPU build /home/mgeldokla/scratch/lisflood/build_cpu/lisflood
13:17:43 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
{'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}

real	0m8.368s
user	0m33.430s
sys	0m0.449s
13:17:43 w9 LISFLOOD-FP benchmark: aug2023_proto_ga1_aug2023_metrowest_20m_ga box (193000.0, 879000.0, 213000.0, 899000.0) res 20.0 m, 18 h from 2023-08-08T07:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
13:17:43 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
13:17:46 probe: {'quadrants': {'NW': 0.05369, 'NE': 0.00894, 'SW': 0.00894, 'SE': 0.00031}, 'flip_y': False, 'flip_x': False, 'scale': 1.0, 'probe_B_ratio': 1.0, 'convention': 'forward'}
13:17:46 elevation: 4 tiles of 10 m
13:17:46 edges (raw DEM at RES): N: nan 0, z 34.6..164.6, median 83.5, >1 m below inner 211 | S: nan 0, z 41.1..159.1, median 86.3, >1 m below inner 145 | W: nan 0, z 82.8..161.8, median 115.0, >1 m below inner 175 | E: nan 0, z 34.2..80.6, median 46.4, >1 m below inner 151
13:17:46 row 0 (north edge) every 20th cell: 130.8 139.7 135.4 136.5 133.1 149.4 144.9 161.3 112.8 108.8 134.1 120.8 108.7 84.3 80.2 82.3 80.9 86.5 79.6 74.0 103.6 121.5 103.2 145.8 136.6 123.4 153.6 115.3 96.5 78.0 67.0 62.2 49.5 51.7 61.7 63.1 61.2 60.9 56.1 39.2 53.5 34.8 34.7 41.4 41.2 50.1 51.3 67.4 94.1 73.8
13:17:46 row 1 every 20th cell: 130.1 139.5 135.3 134.2 133.1 147.6 146.8 161.8 111.6 108.8 134.5 120.3 107.3 84.3 81.1 82.4 80.2 85.3 79.4 74.5 102.9 121.5 101.7 143.4 141.6 120.9 154.8 113.4 94.2 80.6 69.5 63.0 48.4 50.3 61.5 63.1 63.7 61.5 53.7 39.6 52.3 34.8 35.7 42.4 41.0 50.5 53.0 67.1 90.8 76.0
13:17:46 grid 1000 x 1000 = 1.00 M cells at 20 m; sea 0.0%
13:17:47 NLCD impervious: 4/4 tiles, mean 18.7% paved
13:17:47 channels: 59,657 cells burnt, mean 0.20 m (volume-equivalent)
13:17:48 crossings: 998 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 301 notches joined to their outlet (593 cells)
13:17:49 LF_CHAN_ENFORCE=1: 16,100 of 63,153 channel cells lowered (mean 0.65 m, max 9.92 m, cap 10.0 m), 40 corner steps closed
13:17:50 depressions (4-connected): 31,667 cells carved (mean 0.28 m, max 3.99 m), 48 basins deeper than the cap kept, 1s
LF_LOSS=ga: run box outside the SSURGO grid (District 3 only)
FAILED: w9
```

## tail inlets_2780685_6.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2780685_6.out
-rw-r--r-- 1 mgeldokla mgeldokla 3278 Dec 14 13:29 /home/mgeldokla/mass-flood-watch/inlets_2780685_6.out
$ tail -n 25 /home/mgeldokla/mass-flood-watch/inlets_2780685_6.out
  "0.01": 0.0,
  "0.02": 0.0,
  "0.03": 0.0,
  "0.05": 0.0,
  "0.1": 0.3333333333333333
 },
 "pr_auc": {
  "seg": 0.0013052246917101555,
  "seg_chance": 0.0008735804317983277,
  "site": 0.0015192266467352667,
  "site_chance": 0.00037457859907603946
 }
}
37M	/home/mgeldokla/scratch/lisflood/ga_v1/work_ga1_aug2023b_millbury_20m_ga/run_aug2023b_proto_ga1_aug2023b_millbury_20m_ga/out
total 35
drwxr-xr-x  3 mgeldokla mgeldokla     8 Dec 14 13:29 .
drwxr-xr-x 30 mgeldokla mgeldokla    28 Dec 14 13:29 ..
-rw-r--r--  1 mgeldokla mgeldokla     3 Dec 14 13:29 DONE
-rw-r--r--  1 mgeldokla mgeldokla  3573 Dec 14 13:29 flood_meta.json
drwxr-xr-x  3 mgeldokla mgeldokla    11 Dec 14 13:29 full
-rw-r--r--  1 mgeldokla mgeldokla  7052 Dec 14 13:28 gauge_windows.npz
-rw-r--r--  1 mgeldokla mgeldokla  3780 Dec 14 13:29 points.json
-rw-r--r--  1 mgeldokla mgeldokla  2557 Dec 14 13:28 score.json
-rw-r--r--  1 mgeldokla mgeldokla 11987 Dec 14 13:29 score_v2.json
-rw-r--r--  1 mgeldokla mgeldokla  5629 Dec 14 13:28 w9_tail.txt
```

## tail inlets_2780685_7.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2780685_7.out
-rw-r--r-- 1 mgeldokla mgeldokla 3271 Dec 14 13:31 /home/mgeldokla/mass-flood-watch/inlets_2780685_7.out
$ tail -n 25 /home/mgeldokla/mass-flood-watch/inlets_2780685_7.out
  "0.01": 0.1,
  "0.02": 0.2,
  "0.03": 0.3,
  "0.05": 0.3,
  "0.1": 0.5
 },
 "pr_auc": {
  "seg": 0.014351888650029378,
  "seg_chance": 0.004403346543372964,
  "site": 0.017586958039349593,
  "site_chance": 0.002206531332744925
 }
}
38M	/home/mgeldokla/scratch/lisflood/ga_v1/work_ga1_aug2026_leominster_20m_ga/run_aug2026_proto_ga1_aug2026_leominster_20m_ga/out
total 43
drwxr-xr-x  3 mgeldokla mgeldokla     8 Dec 14 13:31 .
drwxr-xr-x 34 mgeldokla mgeldokla    32 Dec 14 13:30 ..
-rw-r--r--  1 mgeldokla mgeldokla     3 Dec 14 13:31 DONE
-rw-r--r--  1 mgeldokla mgeldokla  3579 Dec 14 13:31 flood_meta.json
drwxr-xr-x  3 mgeldokla mgeldokla    11 Dec 14 13:31 full
-rw-r--r--  1 mgeldokla mgeldokla  9433 Dec 14 13:30 gauge_windows.npz
-rw-r--r--  1 mgeldokla mgeldokla  5501 Dec 14 13:30 points.json
-rw-r--r--  1 mgeldokla mgeldokla  2565 Dec 14 13:30 score.json
-rw-r--r--  1 mgeldokla mgeldokla 14612 Dec 14 13:31 score_v2.json
-rw-r--r--  1 mgeldokla mgeldokla  5634 Dec 14 13:29 w9_tail.txt
```

## tail inlets_2780685_8.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2780685_8.out
-rw-r--r-- 1 mgeldokla mgeldokla 3265 Dec 14 13:34 /home/mgeldokla/mass-flood-watch/inlets_2780685_8.out
$ tail -n 25 /home/mgeldokla/mass-flood-watch/inlets_2780685_8.out
  "0.01": 0.5,
  "0.02": 0.5,
  "0.03": 0.75,
  "0.05": 0.75,
  "0.1": 0.75
 },
 "pr_auc": {
  "seg": 0.11394986889082216,
  "seg_chance": 0.0020717131474103584,
  "site": 0.31841397405002336,
  "site_chance": 0.0006383657835939994
 }
}
36M	/home/mgeldokla/scratch/lisflood/ga_v1/work_ga1_jul2021_worcester_20m_ga/run_jul2021_proto_ga1_jul2021_worcester_20m_ga/out
total 35
drwxr-xr-x  3 mgeldokla mgeldokla     8 Dec 14 13:34 .
drwxr-xr-x 38 mgeldokla mgeldokla    36 Dec 14 13:34 ..
-rw-r--r--  1 mgeldokla mgeldokla     3 Dec 14 13:34 DONE
-rw-r--r--  1 mgeldokla mgeldokla  3572 Dec 14 13:34 flood_meta.json
drwxr-xr-x  3 mgeldokla mgeldokla    11 Dec 14 13:34 full
-rw-r--r--  1 mgeldokla mgeldokla  4614 Dec 14 13:33 gauge_windows.npz
-rw-r--r--  1 mgeldokla mgeldokla  5720 Dec 14 13:34 points.json
-rw-r--r--  1 mgeldokla mgeldokla  1593 Dec 14 13:33 score.json
-rw-r--r--  1 mgeldokla mgeldokla 12631 Dec 14 13:34 score_v2.json
-rw-r--r--  1 mgeldokla mgeldokla  5603 Dec 14 13:33 w9_tail.txt
```

## tail inlets_2780685_9.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2780685_9.out
-rw-r--r-- 1 mgeldokla mgeldokla 3250 Dec 14 13:50 /home/mgeldokla/mass-flood-watch/inlets_2780685_9.out
$ tail -n 25 /home/mgeldokla/mass-flood-watch/inlets_2780685_9.out
  "0.01": 0.2,
  "0.02": 0.2,
  "0.03": 0.4,
  "0.05": 0.4,
  "0.1": 0.4
 },
 "pr_auc": {
  "seg": 0.007440933950641791,
  "seg_chance": 0.0011808118081180813,
  "site": 0.006556651526873417,
  "site_chance": 0.0007383343177790904
 }
}
35M	/home/mgeldokla/scratch/lisflood/ga_v1/work_ga1_jul2023_worcester_20m_ga/run_jul2023_proto_ga1_jul2023_worcester_20m_ga/out
total 33
drwxr-xr-x  3 mgeldokla mgeldokla     8 Dec 14 13:50 .
drwxr-xr-x 58 mgeldokla mgeldokla    56 Dec 14 13:43 ..
-rw-r--r--  1 mgeldokla mgeldokla     3 Dec 14 13:50 DONE
-rw-r--r--  1 mgeldokla mgeldokla  3576 Dec 14 13:50 flood_meta.json
drwxr-xr-x  3 mgeldokla mgeldokla    11 Dec 14 13:50 full
-rw-r--r--  1 mgeldokla mgeldokla  3208 Dec 14 13:49 gauge_windows.npz
-rw-r--r--  1 mgeldokla mgeldokla  4889 Dec 14 13:49 points.json
-rw-r--r--  1 mgeldokla mgeldokla  1580 Dec 14 13:49 score.json
-rw-r--r--  1 mgeldokla mgeldokla 12662 Dec 14 13:50 score_v2.json
-rw-r--r--  1 mgeldokla mgeldokla  5599 Dec 14 13:49 w9_tail.txt
```
