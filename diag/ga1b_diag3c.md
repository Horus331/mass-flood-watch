# Turing diagnostics: ga1b_diag3c

2026-12-14T20:58:27Z on compute-2-08.int.turing.wpi.edu, job 2782069, repo e66aef52a9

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
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 70/26/0/96 mixed-
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 drained
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 68/28/0/96 mixed
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 64/32/0/96 mixed-
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 60/36/0/96 mixed-
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 0/96/0/96 reserved
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 52/60/0/112 mixed
```

## tail inlets_2780685_20.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2780685_20.out
-rw-r--r-- 1 mgeldokla mgeldokla 3216 Dec 14 13:58 /home/mgeldokla/mass-flood-watch/inlets_2780685_20.out
$ tail -n 25 /home/mgeldokla/mass-flood-watch/inlets_2780685_20.out
  "0.01": 0.0,
  "0.02": 0.0,
  "0.03": 0.0,
  "0.05": 0.0,
  "0.1": 0.5
 },
 "pr_auc": {
  "seg": 0.004480907947123558,
  "seg_chance": 0.0013227513227513227,
  "site": 0.003218663741064138,
  "site_chance": 0.000441306266548985
 }
}
36M	/home/mgeldokla/scratch/lisflood/ga_v1/work_ga1_sep2019_northbridge_20m_ga/run_sep2019_proto_ga1_sep2019_northbridge_20m_ga/out
total 36
drwxr-xr-x  3 mgeldokla mgeldokla     8 Dec 14 13:58 .
drwxr-xr-x 58 mgeldokla mgeldokla    56 Dec 14 13:43 ..
-rw-r--r--  1 mgeldokla mgeldokla     3 Dec 14 13:58 DONE
-rw-r--r--  1 mgeldokla mgeldokla  3437 Dec 14 13:58 flood_meta.json
drwxr-xr-x  3 mgeldokla mgeldokla    11 Dec 14 13:58 full
-rw-r--r--  1 mgeldokla mgeldokla  9074 Dec 14 13:57 gauge_windows.npz
-rw-r--r--  1 mgeldokla mgeldokla  2563 Dec 14 13:57 points.json
-rw-r--r--  1 mgeldokla mgeldokla  2583 Dec 14 13:57 score.json
-rw-r--r--  1 mgeldokla mgeldokla 11001 Dec 14 13:58 score_v2.json
-rw-r--r--  1 mgeldokla mgeldokla  5587 Dec 14 13:56 w9_tail.txt
```

## tail inlets_2780685_21.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2780685_21.out
-rw-r--r-- 1 mgeldokla mgeldokla 3266 Dec 14 13:39 /home/mgeldokla/mass-flood-watch/inlets_2780685_21.out
$ tail -n 25 /home/mgeldokla/mass-flood-watch/inlets_2780685_21.out
RES=20
RESULTS_ROOT=ga_v1
STORM=jun2020
CPU build /home/mgeldokla/scratch/lisflood/build_cpu/lisflood
13:39:36 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
{'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}

real	0m6.421s
user	0m10.525s
sys	0m0.413s
13:39:36 w9 LISFLOOD-FP benchmark: jun2020_proto_ga1_jun2020_northbridge_20m_ga box (190000.0, 859000.0, 210000.0, 879000.0) res 20.0 m, 18 h from 2020-06-28T14:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
13:39:36 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
13:39:37 probe: {'quadrants': {'NW': 0.05369, 'NE': 0.00894, 'SW': 0.00894, 'SE': 0.00031}, 'flip_y': False, 'flip_x': False, 'scale': 1.0, 'probe_B_ratio': 1.0, 'convention': 'forward'}
13:39:37 elevation: 4 tiles of 10 m
13:39:38 edges (raw DEM at RES): N: nan 0, z 41.1..159.2, median 88.6, >1 m below inner 88 | S: nan 0, z 16.1..167.4, median 84.4, >1 m below inner 187 | W: nan 0, z 65.5..146.7, median 86.4, >1 m below inner 169 | E: nan 0, z 38.3..122.3, median 78.1, >1 m below inner 122
13:39:38 row 0 (north edge) every 20th cell: 78.8 90.0 87.2 85.3 85.4 109.3 124.7 127.8 139.1 134.5 119.6 108.3 87.3 88.8 132.4 150.6 156.5 157.0 141.2 115.0 88.2 91.9 86.1 84.3 97.7 118.6 117.1 108.9 101.0 98.6 76.5 69.8 86.6 87.2 86.3 96.6 86.6 75.9 64.0 63.7 65.8 73.5 87.5 81.5 78.6 60.7 45.1 43.3 42.2 41.4
13:39:38 row 1 every 20th cell: 78.7 89.4 85.7 83.6 87.1 107.8 124.8 128.1 137.6 134.2 115.9 109.6 86.4 88.8 131.9 151.7 156.7 157.1 141.4 115.0 87.0 91.8 85.4 84.0 97.9 120.3 117.2 107.5 101.3 97.6 75.4 70.7 84.7 87.3 86.0 95.5 86.6 75.7 64.4 63.8 65.4 73.4 87.6 81.5 78.6 60.9 45.3 43.7 42.2 41.3
13:39:38 grid 1000 x 1000 = 1.00 M cells at 20 m; sea 0.0%
13:39:38 NLCD impervious: 4/4 tiles, mean 17.1% paved
13:39:39 channels: 54,072 cells burnt, mean 0.18 m (volume-equivalent)
13:39:39 crossings: 592 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 190 notches joined to their outlet (376 cells)
13:39:40 LF_CHAN_ENFORCE=1: 13,696 of 56,261 channel cells lowered (mean 0.48 m, max 9.46 m, cap 10.0 m), 23 corner steps closed
13:39:42 depressions (4-connected): 30,796 cells carved (mean 0.29 m, max 4.0 m), 53 basins deeper than the cap kept, 2s
LF_LOSS=ga: run box outside the SSURGO grid (District 3 only)
FAILED: w9
```

## tail inlets_2780685_22.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2780685_22.out
-rw-r--r-- 1 mgeldokla mgeldokla 3223 Dec 14 13:50 /home/mgeldokla/mass-flood-watch/inlets_2780685_22.out
$ tail -n 25 /home/mgeldokla/mass-flood-watch/inlets_2780685_22.out
  "0.01": 0.0,
  "0.02": 0.0,
  "0.03": 0.0,
  "0.05": 0.25,
  "0.1": 0.5
 },
 "pr_auc": {
  "seg": 0.006575161728663537,
  "seg_chance": 0.003605227579990987,
  "site": 0.008110823084218495,
  "site_chance": 0.0018058690744920992
 }
}
34M	/home/mgeldokla/scratch/lisflood/ga_v1/work_ga1_jun2020b_gardner_20m_ga/run_jun2020b_proto_ga1_jun2020b_gardner_20m_ga/out
total 32
drwxr-xr-x  3 mgeldokla mgeldokla     8 Dec 14 13:50 .
drwxr-xr-x 58 mgeldokla mgeldokla    56 Dec 14 13:43 ..
-rw-r--r--  1 mgeldokla mgeldokla     3 Dec 14 13:50 DONE
-rw-r--r--  1 mgeldokla mgeldokla  3431 Dec 14 13:50 flood_meta.json
drwxr-xr-x  3 mgeldokla mgeldokla    11 Dec 14 13:50 full
-rw-r--r--  1 mgeldokla mgeldokla  3750 Dec 14 13:50 gauge_windows.npz
-rw-r--r--  1 mgeldokla mgeldokla  4362 Dec 14 13:50 points.json
-rw-r--r--  1 mgeldokla mgeldokla  1563 Dec 14 13:50 score.json
-rw-r--r--  1 mgeldokla mgeldokla 11843 Dec 14 13:50 score_v2.json
-rw-r--r--  1 mgeldokla mgeldokla  5582 Dec 14 13:50 w9_tail.txt
```

## tail inlets_2780685_23.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2780685_23.out
-rw-r--r-- 1 mgeldokla mgeldokla 3311 Dec 14 14:00 /home/mgeldokla/mass-flood-watch/inlets_2780685_23.out
$ tail -n 25 /home/mgeldokla/mass-flood-watch/inlets_2780685_23.out
  "0.01": 0.0,
  "0.02": 0.6666666666666666,
  "0.03": 0.6666666666666666,
  "0.05": 0.6666666666666666,
  "0.1": 0.6666666666666666
 },
 "pr_auc": {
  "seg": 0.007879191116875229,
  "seg_chance": 0.0009083683433632338,
  "site": 0.008119045119403482,
  "site_chance": 0.00034083162917518747
 }
}
36M	/home/mgeldokla/scratch/lisflood/ga_v1/work_ga1_aug2020b_worcester_20m_ga/run_aug2020b_proto_ga1_aug2020b_worcester_20m_ga/out
total 34
drwxr-xr-x  3 mgeldokla mgeldokla     8 Dec 14 14:00 .
drwxr-xr-x 58 mgeldokla mgeldokla    56 Dec 14 13:43 ..
-rw-r--r--  1 mgeldokla mgeldokla     3 Dec 14 14:00 DONE
-rw-r--r--  1 mgeldokla mgeldokla  3426 Dec 14 14:00 flood_meta.json
drwxr-xr-x  3 mgeldokla mgeldokla    11 Dec 14 14:00 full
-rw-r--r--  1 mgeldokla mgeldokla  6148 Dec 14 13:59 gauge_windows.npz
-rw-r--r--  1 mgeldokla mgeldokla  3037 Dec 14 13:59 points.json
-rw-r--r--  1 mgeldokla mgeldokla  2559 Dec 14 13:59 score.json
-rw-r--r--  1 mgeldokla mgeldokla 12150 Dec 14 14:00 score_v2.json
-rw-r--r--  1 mgeldokla mgeldokla  5620 Dec 14 13:58 w9_tail.txt
```

## tail inlets_2780685_24.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2780685_24.out
-rw-r--r-- 1 mgeldokla mgeldokla 3275 Dec 14 13:58 /home/mgeldokla/mass-flood-watch/inlets_2780685_24.out
$ tail -n 25 /home/mgeldokla/mass-flood-watch/inlets_2780685_24.out
  "0.01": 0.25,
  "0.02": 0.5,
  "0.03": 0.5,
  "0.05": 0.75,
  "0.1": 1.0
 },
 "pr_auc": {
  "seg": 0.02891183979148443,
  "seg_chance": 0.001052262364082778,
  "site": 0.02082672216420126,
  "site_chance": 0.0004679457182966776
 }
}
38M	/home/mgeldokla/scratch/lisflood/ga_v1/work_ga1_jul2021b_worcester_20m_ga/run_jul2021b_proto_ga1_jul2021b_worcester_20m_ga/out
total 40
drwxr-xr-x  3 mgeldokla mgeldokla     8 Dec 14 13:58 .
drwxr-xr-x 58 mgeldokla mgeldokla    56 Dec 14 13:43 ..
-rw-r--r--  1 mgeldokla mgeldokla     3 Dec 14 13:58 DONE
-rw-r--r--  1 mgeldokla mgeldokla  3922 Dec 14 13:58 flood_meta.json
drwxr-xr-x  3 mgeldokla mgeldokla    11 Dec 14 13:58 full
-rw-r--r--  1 mgeldokla mgeldokla  8001 Dec 14 13:57 gauge_windows.npz
-rw-r--r--  1 mgeldokla mgeldokla  5214 Dec 14 13:57 points.json
-rw-r--r--  1 mgeldokla mgeldokla  2578 Dec 14 13:57 score.json
-rw-r--r--  1 mgeldokla mgeldokla 12648 Dec 14 13:58 score_v2.json
-rw-r--r--  1 mgeldokla mgeldokla  5635 Dec 14 13:56 w9_tail.txt
```

## tail inlets_2780685_25.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2780685_25.out
-rw-r--r-- 1 mgeldokla mgeldokla 3264 Dec 14 13:54 /home/mgeldokla/mass-flood-watch/inlets_2780685_25.out
$ tail -n 25 /home/mgeldokla/mass-flood-watch/inlets_2780685_25.out
  "0.01": 0.0,
  "0.02": 0.2,
  "0.03": 0.5,
  "0.05": 0.5,
  "0.1": 1.0
 },
 "pr_auc": {
  "seg": 0.0051683228924271195,
  "seg_chance": 0.0005425935973955507,
  "site": 0.005210992267559861,
  "site_chance": 0.000271370420624152
 }
}
36M	/home/mgeldokla/scratch/lisflood/ga_v1/work_ga1_jul2023b_worcester_20m_ga/run_jul2023b_proto_ga1_jul2023b_worcester_20m_ga/out
total 35
drwxr-xr-x  3 mgeldokla mgeldokla     8 Dec 14 13:54 .
drwxr-xr-x 58 mgeldokla mgeldokla    56 Dec 14 13:43 ..
-rw-r--r--  1 mgeldokla mgeldokla     3 Dec 14 13:54 DONE
-rw-r--r--  1 mgeldokla mgeldokla  3597 Dec 14 13:54 flood_meta.json
drwxr-xr-x  3 mgeldokla mgeldokla    11 Dec 14 13:54 full
-rw-r--r--  1 mgeldokla mgeldokla  7458 Dec 14 13:53 gauge_windows.npz
-rw-r--r--  1 mgeldokla mgeldokla  2538 Dec 14 13:53 points.json
-rw-r--r--  1 mgeldokla mgeldokla  2559 Dec 14 13:53 score.json
-rw-r--r--  1 mgeldokla mgeldokla 11582 Dec 14 13:54 score_v2.json
-rw-r--r--  1 mgeldokla mgeldokla  5634 Dec 14 13:52 w9_tail.txt
```

## tail inlets_2780685_26.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2780685_26.out
-rw-r--r-- 1 mgeldokla mgeldokla 3282 Dec 14 13:58 /home/mgeldokla/mass-flood-watch/inlets_2780685_26.out
$ tail -n 25 /home/mgeldokla/mass-flood-watch/inlets_2780685_26.out
  "0.01": 0.25,
  "0.02": 0.25,
  "0.03": 0.25,
  "0.05": 0.25,
  "0.1": 0.5
 },
 "pr_auc": {
  "seg": 0.008602060052124078,
  "seg_chance": 0.002167316861725184,
  "site": 0.008858104976389536,
  "site_chance": 0.0008680555555555555
 }
}
37M	/home/mgeldokla/scratch/lisflood/ga_v1/work_ga1_jul2023c_fitchburg_20m_ga/run_jul2023c_proto_ga1_jul2023c_fitchburg_20m_ga/out
total 39
drwxr-xr-x  3 mgeldokla mgeldokla     8 Dec 14 13:58 .
drwxr-xr-x 58 mgeldokla mgeldokla    56 Dec 14 13:43 ..
-rw-r--r--  1 mgeldokla mgeldokla     3 Dec 14 13:58 DONE
-rw-r--r--  1 mgeldokla mgeldokla  3587 Dec 14 13:58 flood_meta.json
drwxr-xr-x  3 mgeldokla mgeldokla    11 Dec 14 13:58 full
-rw-r--r--  1 mgeldokla mgeldokla  9197 Dec 14 13:57 gauge_windows.npz
-rw-r--r--  1 mgeldokla mgeldokla  4063 Dec 14 13:57 points.json
-rw-r--r--  1 mgeldokla mgeldokla  2566 Dec 14 13:57 score.json
-rw-r--r--  1 mgeldokla mgeldokla 12371 Dec 14 13:58 score_v2.json
-rw-r--r--  1 mgeldokla mgeldokla  5609 Dec 14 13:56 w9_tail.txt
```

## tail inlets_2780685_27.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2780685_27.out
-rw-r--r-- 1 mgeldokla mgeldokla 3226 Dec 14 13:54 /home/mgeldokla/mass-flood-watch/inlets_2780685_27.out
$ tail -n 25 /home/mgeldokla/mass-flood-watch/inlets_2780685_27.out
  "0.01": 0.0,
  "0.02": 0.0,
  "0.03": 0.0,
  "0.05": 0.0,
  "0.1": 0.0
 },
 "pr_auc": {
  "seg": 0.00409555192549616,
  "seg_chance": 0.002277904328018223,
  "site": 0.0021747014053728193,
  "site_chance": 0.001519756838905775
 }
}
36M	/home/mgeldokla/scratch/lisflood/ga_v1/work_ga1_jul2023d_hubbardston_20m_ga/run_jul2023d_proto_ga1_jul2023d_hubbardston_20m_ga/out
total 33
drwxr-xr-x  3 mgeldokla mgeldokla     8 Dec 14 13:54 .
drwxr-xr-x 58 mgeldokla mgeldokla    56 Dec 14 13:43 ..
-rw-r--r--  1 mgeldokla mgeldokla     3 Dec 14 13:54 DONE
-rw-r--r--  1 mgeldokla mgeldokla  3591 Dec 14 13:54 flood_meta.json
drwxr-xr-x  3 mgeldokla mgeldokla    11 Dec 14 13:54 full
-rw-r--r--  1 mgeldokla mgeldokla  6327 Dec 14 13:54 gauge_windows.npz
-rw-r--r--  1 mgeldokla mgeldokla  2236 Dec 14 13:54 points.json
-rw-r--r--  1 mgeldokla mgeldokla  2744 Dec 14 13:54 score.json
-rw-r--r--  1 mgeldokla mgeldokla 10898 Dec 14 13:54 score_v2.json
-rw-r--r--  1 mgeldokla mgeldokla  5630 Dec 14 13:53 w9_tail.txt
```
