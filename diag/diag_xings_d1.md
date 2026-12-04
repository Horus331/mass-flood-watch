# Turing diagnostics: diag_xings_d1

2026-12-04T02:59:53Z on compute-2-02.int.turing.wpi.edu, job 2648404, repo 99a44a3d7

## disk and quota

```
$ df -h /home/mgeldokla /home/mgeldokla/scratch /home/mgeldokla/scratch/lisflood
Filesystem                                                                                                                                                        Size  Used Avail Use% Mounted on
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/home/1c0b431a-0173-438f-85b5-1dfe3ac805cc     1.8P  1.2P  624T  66% /home
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  624T  66% /scratch
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  624T  66% /scratch
$ readlink -f /home/mgeldokla/scratch
/scratch/mgeldokla
$ quota -s
timeout: failed to run command 'quota': Permission denied
$ bash -c du -sh /home/mgeldokla/scratch/lisflood/* 2>/dev/null | sort -h | tail -n 50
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
28G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120400_m7
29G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_a_m1100z
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_18z_nb10p90
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_18z_nb20p75
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_18z_raw
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_sep2023_18z
34G	/home/mgeldokla/scratch/lisflood/amcnwm_v1
34G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120400_m6
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120400_m3
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120400_m5
41G	/home/mgeldokla/scratch/lisflood/inlets_v1
41G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120400_m0
41G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120400_m1
41G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120400_m2
41G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120400_m4
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_any
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_t2
$ du -sh /home/mgeldokla/scratch/lisflood
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120400_m7/results/res-0373.elev.gz.tmp': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120400_m7/results/res-0373.elev': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120400_m6/results/res-0495.Qy': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120400_m6/results/res-0494.Qx': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120400_m6/results/res-0493.wd': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120400_m6/results/res-0493.Qy': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120400_m6/results/res-0493.elev': No such file or directory
6.6T	/home/mgeldokla/scratch/lisflood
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
2600464 q_dm_sep2022_vp_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2647359_7 q_fcd3_forecast_d3_2026120400_post short PENDING 0:00 8:00:00 (Dependency) N/A
2647359_6 q_fcd3_forecast_d3_2026120400_post short PENDING 0:00 8:00:00 (Dependency) N/A
2647774 q_marl_readout_blk3 short PENDING 0:00 1:00:00 (Dependency) N/A
2648403 flood_queue short PENDING 0:00 20:00 (BeginTime) N/A
2647359_3 q_fcd3_forecast_d3_2026120400_post short RUNNING 1:19 8:00:00 compute-4-05 N/A
2647359_5 q_fcd3_forecast_d3_2026120400_post short RUNNING 1:19 8:00:00 compute-4-08 N/A
2647359_4 q_fcd3_forecast_d3_2026120400_post short RUNNING 1:50 8:00:00 compute-4-05 N/A
2647359_2 q_fcd3_forecast_d3_2026120400_post short RUNNING 3:51 8:00:00 compute-3-01 N/A
2647359_1 q_fcd3_forecast_d3_2026120400_post short RUNNING 21:01 8:00:00 compute-2-08 N/A
2647359_0 q_fcd3_forecast_d3_2026120400_post short RUNNING 22:02 8:00:00 compute-2-08 N/A
2647358_7 q_fcd3_forecast_d3_2026120400 short RUNNING 29:07 3:00:00 gpu-4-12 gres/gpu:1
2647358_6 q_fcd3_forecast_d3_2026120400 short RUNNING 31:08 3:00:00 gpu-5-31 gres/gpu:1
2647773 q_dm_aug2023b_blk3_post short RUNNING 21:32 6:00:00 compute-2-04 N/A
2648404 q_diag_xings_d1 short RUNNING 4:21 30:00 compute-2-02 N/A
array tasks expanded: 15, job records: 15
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2600464 short     mgeldokl     117496          0      50186      66305          6       1000
        2647359 short     mgeldokl      67625          0        315      66305          6       1000
        2647367 short     mgeldokl      67625          0        315      66305          6       1000
        2647774 short     mgeldokl      67474          0        165      66305          5       1000
        2648403 short     mgeldokl      67325          0         15      66305          5       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G mixed
      4 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G mixed-
      7 aswin-02 EPYC-7543 (null) reserved
      8 compute-2-01 EPYC-7543,AMD (null) mixed
      1 compute-3-02 EPYC-9654,AMD (null) allocated
      7 compute-3-01 EPYC-9654,AMD (null) mixed
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G mixed-
      2 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G mixed-
      2 compute-4-01 Intel,6767P (null) idle
      5 compute-4-03 Intel,6767P (null) mixed
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G reserved
      1 gpu-5-28 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed
     11 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed-
      1 gpu-6-17 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G draining
      2 gpu-6-01 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed
     17 gpu-6-02 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed-
      1 gpu-3-01 V100 gpu:V100:10(S:0-1),gpumem:no_consume:32G drained
      1 $ sinfo -N -p short -o %N %f %G %T --noheader
$ squeue -p short -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2413510 ttjokro 173416 N/A DependencyNeverSatisfied
2210407 zhuang5 157902 N/A DependencyNeverSatisfied
2210346 zhuang5 157902 N/A DependencyNeverSatisfied
2422034 bluitel 145465 N/A DependencyNeverSatisfied
2589697 zhuang5 126200 N/A Dependency
2600464 mgeldokla 117496 N/A DependencyNeverSatisfied
2426714 aakarande 107239 N/A DependencyNeverSatisfied
2426715 aakarande 107237 N/A Dependency
2426647 aakarande 107237 N/A DependencyNeverSatisfied
2638299_[0] grseyouri 79960 gres/gpu:1 Dependency
2639607 vajagadeesh 76964 N/A DependencyNeverSatisfied
2639732 vajagadeesh 76929 N/A DependencyNeverSatisfied
2639864 vajagadeesh 76869 N/A DependencyNeverSatisfied
2641633 vajagadeesh 76299 N/A DependencyNeverSatisfied
2644072 vajagadeesh 75445 N/A DependencyNeverSatisfied
2618167_[0-2,4-7] rvwani 74768 gres/gpu:4 Priority
2648354_[12-19%12] vajagadeesh 74080 N/A JobArrayTaskLimit
2648368 vajagadeesh 74075 N/A Dependency
2648406_[12-15%12] vajagadeesh 74061 N/A JobArrayTaskLimit
2648485 vajagadeesh 74058 N/A Dependency
2596010_11 rvwani 73222 gres/gpu:4 Priority
2631484 wzhao8 73057 gres/gpu:1,gres/gpumem:44G Priority
2632058 wzhao8 72888 gres/gpu:1,gres/gpumem:44G Priority
2596010_13 rvwani 71995 gres/gpu:4 Priority
2648558 wgerych 68215 gres/gpu:1,gres/gpumem:48G Priority
2648557 wgerych 68215 gres/gpu:1,gres/gpumem:48G Priority
2648559 wgerych 68214 N/A Dependency
2647359_7 mgeldokla 67625 N/A Dependency
2647359_6 mgeldokla 67625 N/A Dependency
2647774 mgeldokla 67474 N/A Dependency
2648556 mingersoll 67400 N/A Priority
2648403 mgeldokla 67325 N/A BeginTime
2648312 vmullur 66473 gres/gpu:L40S:1 Priority
2626647_[4-11] rvwani 65710 gres/gpu:1 Priority
2645004 mataeikachooei 61560 gres/gpu:4 Priority
2645003 mataeikachooei 61560 gres/gpu:4 Priority
2645002 mataeikachooei 61560 gres/gpu:4 Priority
2645001 mataeikachooei 61560 gres/gpu:4 Priority
2647274 yzhao19 60388 N/A Dependency
2623115 egsmith 58854 gres/gpu:1 Dependency
2623114 egsmith 58854 gres/gpu:1 Dependency
2644985 rsaadatifard 45123 gres/gpu:4 Priority
2615758 xzeng4 39370 N/A Dependency
2635257 ajamali 26817 gres/gpu:H200:1 Priority
2635577 ajamali 26630 gres/gpu:H200:1 Priority
2635721 ajamali 26464 gres/gpu:H200:1 Priority
2618870 oiguest 23902 gres/gpu:1 Dependency
2618869 oiguest 23902 gres/gpu:1 Dependency
2618868 oiguest 23902 gres/gpu:1 Dependency
2618867 oiguest 23902 gres/gpu:1 Dependency
2618866 oiguest 23902 gres/gpu:1 DependencyNeverSatisfied
2642842 ajamali 23351 gres/gpu:H200:1 Priority
2644156 ajamali 22956 gres/gpu:H200:1 Priority
2644589 ajamali 22815 gres/gpu:H200:1 Priority
2645993 ajamali 22255 gres/gpu:H200:1 Priority
2646083 ajamali 22193 gres/gpu:H200:1 Priority
2647938 ajamali 21720 gres/gpu:H200:1 Priority
2633945_[1-4] tdappenzeller 19790 gres/gpu:1,gres/gpumem:140G Priority
2634542_[7-8] tdappenzeller 19208 gres/gpu:2,gres/gpumem:140G Priority
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2647050 ynooran 80135 N/A Dependency
2645904 wzhao8 75188 gres/gpu:1,gres/gpumem:43G QOSMaxGRESPerUser
2645989 wzhao8 75173 gres/gpu:1,gres/gpumem:33G QOSMaxGRESPerUser
2646002 wzhao8 75171 gres/gpu:1,gres/gpumem:44G QOSMaxGRESPerUser
2646129 wzhao8 75093 gres/gpu:1,gres/gpumem:44G QOSMaxGRESPerUser
2646247 wzhao8 75078 gres/gpu:1,gres/gpumem:44G QOSMaxGRESPerUser
2647081 wzhao8 74885 gres/gpu:1,gres/gpumem:46G QOSMaxGRESPerUser
2629907 tvnguyen 62535 gres/gpu:H200:1 Dependency
2628224 pbaskar 22829 gres/gpu:L40S:1 Dependency
2628222 pbaskar 22829 gres/gpu:L40S:1 Dependency
2647894 cgaddipati 5397 gres/gpu:rtx_pro_6000_b:1 Priority
2647895 cgaddipati 5397 gres/gpu:rtx_pro_6000_b:1 Priority
2647916 cgaddipati 5397 gres/gpu:rtx_pro_6000_b:1 Dependency
2647915 cgaddipati 5397 gres/gpu:rtx_pro_6000_b:1 Dependency
2647914 cgaddipati 5397 gres/gpu:rtx_pro_6000_b:1 Dependency
2647913 cgaddipati 5397 gres/gpu:rtx_pro_6000_b:1 Dependency
2647912 cgaddipati 5397 gres/gpu:rtx_pro_6000_b:1 Dependency
2647911 cgaddipati 5397 gres/gpu:rtx_pro_6000_b:1 Dependency
2647910 cgaddipati 5397 gres/gpu:rtx_pro_6000_b:1 Dependency
2647909 cgaddipati 5397 gres/gpu:rtx_pro_6000_b:1 Dependency
2647908 cgaddipati 5397 gres/gpu:rtx_pro_6000_b:1 Dependency
2647907 cgaddipati 5397 gres/gpu:rtx_pro_6000_b:1 Dependency
2647906 cgaddipati 5397 gres/gpu:rtx_pro_6000_b:1 Dependency
2647905 cgaddipati 5397 gres/gpu:rtx_pro_6000_b:1 Dependency
2647904 cgaddipati 5397 gres/gpu:rtx_pro_6000_b:1 Dependency
2647903 cgaddipati 5397 gres/gpu:rtx_pro_6000_b:1 Dependency
2647901 cgaddipati 5397 gres/gpu:rtx_pro_6000_b:1 Dependency
2647900 cgaddipati 5397 gres/gpu:rtx_pro_6000_b:1 Dependency
2647899 cgaddipati 5397 gres/gpu:rtx_pro_6000_b:1 Dependency
2647897 cgaddipati 5397 gres/gpu:rtx_pro_6000_b:1 Dependency
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
     16 N/A compute-3-01
      9 N/A compute-2-04
      7 N/A compute-2-02
      6 N/A compute-2-07
      5 N/A compute-2-08
      3 gres/gpu:1 gpu-5-32
      3 N/A compute-4-06
      3 N/A compute-3-02
      3 N/A compute-2-03
      2 gres/gpu:A100:1 gpu-4-11
      2 gres/gpu:1,gres/gpumem:80G gpu-6-05
      2 gres/gpu:1,gres/gpumem:80G gpu-4-12
      2 gres/gpu:1,gres/gpumem:46G gpu-5-21
      2 gres/gpu:1,gres/gpumem:45G gpu-5-26
      2 gres/gpu:1,gres/gpumem:45G gpu-5-22
      2 gres/gpu:1 whitehill-0-02
      2 gres/gpu:1 gpu-6-19
      2 gres/gpu:1 gpu-6-16
      2 gres/gpu:1 gpu-6-15
      2 gres/gpu:1 gpu-6-09
      2 gres/gpu:1 gpu-5-44
      2 gres/gpu:1 gpu-5-41
      2 gres/gpu:1 gpu-5-25
      2 gres/gpu:1 gpu-5-24
      2 gres/gpu:1 gpu-5-23
      2 gres/gpu:1 gpu-5-11
      2 gres/gpu:1 gpu-4-15
      2 N/A compute-4-05
      2 N/A compute-3-08
      2 N/A compute-3-04
$ sinfo -p short -N -o %N %G %C %T --noheader
aswin-02 (null) 0/64/0/64 reserved
aswin-03 (null) 0/64/0/64 reserved
aswin-04 (null) 0/64/0/64 reserved
aswin-05 (null) 0/64/0/64 reserved
aswin-06 (null) 0/64/0/64 reserved
aswin-07 (null) 0/64/0/64 reserved
aswin-08 (null) 0/64/0/64 reserved
compute-2-01 (null) 60/4/0/64 mixed
compute-2-02 (null) 60/4/0/64 mixed
compute-2-03 (null) 61/3/0/64 mixed
compute-2-04 (null) 41/23/0/64 mixed
compute-2-05 (null) 63/1/0/64 mixed
compute-2-06 (null) 42/22/0/64 mixed
compute-2-07 (null) 46/18/0/64 mixed
compute-2-08 (null) 33/31/0/64 mixed
compute-3-01 (null) 189/3/0/192 mixed
compute-3-02 (null) 192/0/0/192 allocated
compute-3-03 (null) 32/160/0/192 mixed
compute-3-04 (null) 164/28/0/192 mixed
compute-3-05 (null) 48/144/0/192 mixed
compute-3-06 (null) 88/104/0/192 mixed
compute-3-07 (null) 24/168/0/192 mixed
compute-3-08 (null) 128/64/0/192 mixed
compute-4-01 (null) 0/128/0/128 idle
compute-4-02 (null) 0/128/0/128 idle
compute-4-03 (null) 64/64/0/128 mixed
compute-4-05 (null) 57/71/0/128 mixed
compute-4-06 (null) 49/79/0/128 mixed
compute-4-07 (null) 2/126/0/128 mixed
compute-4-08 (null) 100/28/0/128 mixed
gpu-3-01 gpu:V100:10(S:0-1),gpumem:no_consume:32G 0/0/80/80 drained
gpu-4-11 gpu:A100:4,gpumem:no_consume:80G 24/40/0/64 mixed-
gpu-4-12 gpu:A100:4,gpumem:no_consume:80G 28/36/0/64 mixed-
gpu-4-14 gpu:A100:4,gpumem:no_consume:80G 14/50/0/64 mixed-
gpu-4-15 gpu:A100:4,gpumem:no_consume:80G 48/16/0/64 mixed-
gpu-5-11 gpu:H100:4(S:0-1),gpumem:no_consume:80G 16/112/0/128 mixed-
gpu-5-21 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 20/76/0/96 mixed-
gpu-5-22 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 38/58/0/96 mixed-
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 20/76/0/96 mixed-
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 22/74/0/96 mixed-
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 60/36/0/96 mixed-
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 26/70/0/96 mixed-
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 32/64/0/96 mixed-
gpu-5-28 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 40/56/0/96 mixed
gpu-5-31 gpu:H200:8(S:0-1),gpumem:no_consume:141G 38/90/0/128 mixed-
gpu-5-32 gpu:H200:8(S:0-1),gpumem:no_consume:141G 60/68/0/128 mixed-
gpu-5-41 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 36/60/0/96 mixed-
gpu-5-42 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 6/90/0/96 mixed-
gpu-5-43 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 82/14/0/96 mixed-
gpu-5-44 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 28/68/0/96 mixed-
gpu-6-01 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed
gpu-6-02 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 6/90/0/96 mixed-
gpu-6-03 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 40/56/0/96 mixed-
gpu-6-04 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 6/90/0/96 mixed-
gpu-6-05 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 4/92/0/96 mixed-
gpu-6-06 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 4/92/0/96 mixed
gpu-6-07 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 36/60/0/96 mixed-
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 6/90/0/96 mixed-
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 40/56/0/96 mixed-
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed-
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-14 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-15 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 4/0/92/96 draining
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed-
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 48/48/0/96 mixed-
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 0/96/0/96 reserved
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 12/100/0/112 mixed
```

## work folder run_aug2023b_proto_dm_aug2023b_blk2

```
$ du -sh /home/mgeldokla/scratch/lisflood/run_aug2023b_proto_dm_aug2023b_blk2
12G	/home/mgeldokla/scratch/lisflood/run_aug2023b_proto_dm_aug2023b_blk2
$ ls -la /home/mgeldokla/scratch/lisflood/run_aug2023b_proto_dm_aug2023b_blk2/out
total 588841
drwxrwxr-x 2 mgeldokla mgeldokla        16 Dec  4 01:23 .
drwxrwxr-x 4 mgeldokla mgeldokla        11 Dec  4 01:22 ..
-rw-rw-r-- 1 mgeldokla mgeldokla  34015295 Dec  4 01:22 frames_cm.npz
-rw-rw-r-- 1 mgeldokla mgeldokla  70200128 Dec  4 01:22 hmax.npy
-rw-rw-r-- 1 mgeldokla mgeldokla  70200128 Dec  4 01:22 hsnap.npy
-rw-rw-r-- 1 mgeldokla mgeldokla     32051 Dec  4 01:23 lisflood.mass
-rw-rw-r-- 1 mgeldokla mgeldokla   1740952 Dec  4 01:23 lisflood_stdout.txt
-rw-rw-r-- 1 mgeldokla mgeldokla      5587 Dec  4 01:23 meta.json
-rw-rw-r-- 1 mgeldokla mgeldokla 180460223 Dec  4 01:23 rainstats.npz
-rw-rw-r-- 1 mgeldokla mgeldokla       100 Dec  4 01:23 run.bci
-rw-rw-r-- 1 mgeldokla mgeldokla       222 Dec  4 01:23 run.par
-rw-rw-r-- 1 mgeldokla mgeldokla    679091 Dec  4 01:22 timing.npz
-rw-rw-r-- 1 mgeldokla mgeldokla  26711951 Dec  4 01:22 vel_max.npz
-rw-rw-r-- 1 mgeldokla mgeldokla  10263914 Dec  4 01:23 w9_log.txt
-rw-rw-r-- 1 mgeldokla mgeldokla  17550128 Dec  4 01:22 watermask.npy
-rw-rw-r-- 1 mgeldokla mgeldokla   2242812 Dec  4 01:23 xings.json
-rw-rw-r-- 1 mgeldokla mgeldokla  70200128 Dec  4 01:22 z.npy
-rw-rw-r-- 1 mgeldokla mgeldokla 118666599 Dec  4 01:22 z_raw.npz
$ du -sh /home/mgeldokla/scratch/lisflood/run_aug2023b_proto_dm_aug2023b_blk2/results
8.9G	/home/mgeldokla/scratch/lisflood/run_aug2023b_proto_dm_aug2023b_blk2/results
wd: 37 files, last res-0036.wd 105304633 bytes
elev: 37 files, last res-0036.elev 137225602 bytes
Vx: 0 files, last none  bytes
Vy: 0 files, last none  bytes
Qx: 0 files, last none  bytes
Qy: 0 files, last none  bytes
-rw-rw-r-- 1 mgeldokla mgeldokla 105304633 Dec  4 01:06 res-0033.wd
-rw-rw-r-- 1 mgeldokla mgeldokla 137225605 Dec  4 01:06 res-0034.elev
-rw-rw-r-- 1 mgeldokla mgeldokla 105304633 Dec  4 01:06 res-0034.wd
-rw-rw-r-- 1 mgeldokla mgeldokla 137225603 Dec  4 01:06 res-0035.elev
-rw-rw-r-- 1 mgeldokla mgeldokla 105304633 Dec  4 01:06 res-0035.wd
-rw-rw-r-- 1 mgeldokla mgeldokla 137225602 Dec  4 01:06 res-0036.elev
-rw-rw-r-- 1 mgeldokla mgeldokla 105304633 Dec  4 01:06 res-0036.wd
-rw-rw-r-- 1 mgeldokla mgeldokla 161907827 Dec  4 01:06 res.inittm
-rw-rw-r-- 1 mgeldokla mgeldokla     32051 Dec  4 01:06 res.mass
-rw-rw-r-- 1 mgeldokla mgeldokla 105304633 Dec  4 01:06 res.max
-rw-rw-r-- 1 mgeldokla mgeldokla 162326646 Dec  4 01:06 res.maxtm
-rw-rw-r-- 1 mgeldokla mgeldokla 106322847 Dec  4 01:06 res.totaltm
```

## work folder run_sep2021_proto_dm_sep2021_ref

```
$ du -sh /home/mgeldokla/scratch/lisflood/run_sep2021_proto_dm_sep2021_ref
15G	/home/mgeldokla/scratch/lisflood/run_sep2021_proto_dm_sep2021_ref
$ ls -la /home/mgeldokla/scratch/lisflood/run_sep2021_proto_dm_sep2021_ref/out
total 597362
drwxrwxr-x 2 mgeldokla mgeldokla        16 Nov 28 19:37 .
drwxrwxr-x 4 mgeldokla mgeldokla        11 Nov 27 04:07 ..
-rw-rw-r-- 1 mgeldokla mgeldokla  85661803 Nov 28 19:37 frames_cm.npz
-rw-rw-r-- 1 mgeldokla mgeldokla  70200128 Nov 28 19:37 hmax.npy
-rw-rw-r-- 1 mgeldokla mgeldokla  70200128 Nov 28 19:37 hsnap.npy
-rw-rw-r-- 1 mgeldokla mgeldokla     42635 Nov 28 19:38 lisflood.mass
-rw-rw-r-- 1 mgeldokla mgeldokla   2324575 Nov 28 19:38 lisflood_stdout.txt
-rw-rw-r-- 1 mgeldokla mgeldokla      6622 Nov 28 19:38 meta.json
-rw-rw-r-- 1 mgeldokla mgeldokla 167615243 Nov 28 19:38 rainstats.npz
-rw-rw-r-- 1 mgeldokla mgeldokla       100 Nov 28 19:38 run.bci
-rw-rw-r-- 1 mgeldokla mgeldokla       222 Nov 28 19:38 run.par
-rw-rw-r-- 1 mgeldokla mgeldokla   1957545 Nov 28 19:37 timing.npz
-rw-rw-r-- 1 mgeldokla mgeldokla    137541 Nov 28 19:37 vel_max.npz
-rw-rw-r-- 1 mgeldokla mgeldokla   5287142 Nov 28 19:38 w9_log.txt
-rw-rw-r-- 1 mgeldokla mgeldokla  17550128 Nov 28 19:37 watermask.npy
-rw-rw-r-- 1 mgeldokla mgeldokla   1843393 Nov 28 19:38 xings.json
-rw-rw-r-- 1 mgeldokla mgeldokla  70200128 Nov 28 19:37 z.npy
-rw-rw-r-- 1 mgeldokla mgeldokla 118666599 Nov 28 19:37 z_raw.npz
$ du -sh /home/mgeldokla/scratch/lisflood/run_sep2021_proto_dm_sep2021_ref/results
12G	/home/mgeldokla/scratch/lisflood/run_sep2021_proto_dm_sep2021_ref/results
wd: 49 files, last res-0048.wd 105304633 bytes
elev: 49 files, last res-0048.elev 137225870 bytes
Vx: 0 files, last none  bytes
Vy: 0 files, last none  bytes
Qx: 0 files, last none  bytes
Qy: 0 files, last none  bytes
-rw-rw-r-- 1 mgeldokla mgeldokla 105304633 Nov 27 03:03 res-0045.wd
-rw-rw-r-- 1 mgeldokla mgeldokla 137225895 Nov 27 03:03 res-0046.elev
-rw-rw-r-- 1 mgeldokla mgeldokla 105304633 Nov 27 03:03 res-0046.wd
-rw-rw-r-- 1 mgeldokla mgeldokla 137225882 Nov 27 03:04 res-0047.elev
-rw-rw-r-- 1 mgeldokla mgeldokla 105304633 Nov 27 03:04 res-0047.wd
-rw-rw-r-- 1 mgeldokla mgeldokla 137225870 Nov 27 03:04 res-0048.elev
-rw-rw-r-- 1 mgeldokla mgeldokla 105304633 Nov 27 03:04 res-0048.wd
-rw-rw-r-- 1 mgeldokla mgeldokla 127119721 Nov 27 03:04 res.inittm
-rw-rw-r-- 1 mgeldokla mgeldokla     42635 Nov 27 03:04 res.mass
-rw-rw-r-- 1 mgeldokla mgeldokla 105304633 Nov 27 03:04 res.max
-rw-rw-r-- 1 mgeldokla mgeldokla 133165615 Nov 27 03:04 res.maxtm
-rw-rw-r-- 1 mgeldokla mgeldokla 108129243 Nov 27 03:04 res.totaltm
```

## tail $LF_WORK/run_aug2023b_proto_dm_aug2023b_blk2/out/xings.json

```
$ tail -n 5 /home/mgeldokla/scratch/lisflood/run_aug2023b_proto_dm_aug2023b_blk2/out/xings.json
{"note": "crossing notches: block rows r0..r1-1, cols c0..c1-1; zmin lowest ground within LF_BREACH_M, zcrest highest DEM cell of the block before the cut, zcut notch level, n_eq Manning n of a sized notch (LF_BREACH_SIZED), q_peak_m3s peak flow through the block (LF_QOUT, 30-min snapshots)", "sized": false, "qout": true, "crossings": [{"id": "u50780", "r": 856, "c": 3764, "r0": 855, "r1": 858, "c
```
