# Turing diagnostics: diag_cpufault_mass_cfl35

2026-12-12T06:40:31Z on compute-2-06.int.turing.wpi.edu, job 2775309, repo b9d4e03b6b

## disk and quota

```
$ df -h /home/mgeldokla /home/mgeldokla/scratch /home/mgeldokla/scratch/lisflood
Filesystem                                                                                                                                                        Size  Used Avail Use% Mounted on
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/home/1c0b431a-0173-438f-85b5-1dfe3ac805cc     1.8P  1.2P  611T  66% /home
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  611T  66% /scratch
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  611T  66% /scratch
$ readlink -f /home/mgeldokla/scratch
/scratch/mgeldokla
$ quota -s
timeout: failed to run command 'quota': Permission denied
$ bash -c du -sh /home/mgeldokla/scratch/lisflood/* 2>/dev/null | sort -h | tail -n 50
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
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_any
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_t2
195G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_probe_d3_10m_sep2023
$ du -sh /home/mgeldokla/scratch/lisflood
8.3T	/home/mgeldokla/scratch/lisflood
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
short* up 1-00:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
short* up 1-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
short* up 1-00:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
short* up 1-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
short* up 1-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
short* up 1-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
short* up 1-00:00:00 30 (null) 64+ 512000+
short* up 1-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
short* up 1-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
long up 7-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
long up 7-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
long up 7-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
long up 7-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
long up 7-00:00:00 30 (null) 64+ 512000+
long up 7-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
long up 7-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
quick up 12:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
quick up 12:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
quick up 12:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
quick up 12:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
quick up 12:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
quick up 12:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
quick up 12:00:00 30 (null) 64+ 512000+
quick up 12:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
quick up 12:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
research up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
research up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
research up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
research up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
research up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
research up infinite 24 (null) 64+ 512000+
research up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
scavenger up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
scavenger up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
scavenger up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
scavenger up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
scavenger up infinite 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
scavenger up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
scavenger up infinite 31 (null) 64+ 512000+
scavenger up infinite 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
scavenger up infinite 8 gpu:A30:4(S:0-1),gpumem:no_consume:24G 96 244140
scavenger up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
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
2770204_[0-7] q_fcd3_forecast_d3_2026121112 short PENDING 0:00 3:00:00 (Priority) gres/gpu:1
2770205_7 q_fcd3_forecast_d3_2026121112_post short PENDING 0:00 8:00:00 (Dependency) N/A
2770205_6 q_fcd3_forecast_d3_2026121112_post short PENDING 0:00 8:00:00 (Dependency) N/A
2770205_5 q_fcd3_forecast_d3_2026121112_post short PENDING 0:00 8:00:00 (Dependency) N/A
2770205_4 q_fcd3_forecast_d3_2026121112_post short PENDING 0:00 8:00:00 (Dependency) N/A
2770205_3 q_fcd3_forecast_d3_2026121112_post short PENDING 0:00 8:00:00 (Dependency) N/A
2770205_2 q_fcd3_forecast_d3_2026121112_post short PENDING 0:00 8:00:00 (Dependency) N/A
2770205_1 q_fcd3_forecast_d3_2026121112_post short PENDING 0:00 8:00:00 (Dependency) N/A
2770205_0 q_fcd3_forecast_d3_2026121112_post short PENDING 0:00 8:00:00 (Dependency) N/A
2774299_[0-7] q_fcd3_forecast_d3_2026121118 short PENDING 0:00 3:00:00 (Priority) gres/gpu:1
2774300_7 q_fcd3_forecast_d3_2026121118_post short PENDING 0:00 8:00:00 (Dependency) N/A
2774300_6 q_fcd3_forecast_d3_2026121118_post short PENDING 0:00 8:00:00 (Dependency) N/A
2774300_5 q_fcd3_forecast_d3_2026121118_post short PENDING 0:00 8:00:00 (Dependency) N/A
2774300_4 q_fcd3_forecast_d3_2026121118_post short PENDING 0:00 8:00:00 (Dependency) N/A
2774300_3 q_fcd3_forecast_d3_2026121118_post short PENDING 0:00 8:00:00 (Dependency) N/A
2774300_2 q_fcd3_forecast_d3_2026121118_post short PENDING 0:00 8:00:00 (Dependency) N/A
2774300_1 q_fcd3_forecast_d3_2026121118_post short PENDING 0:00 8:00:00 (Dependency) N/A
2774300_0 q_fcd3_forecast_d3_2026121118_post short PENDING 0:00 8:00:00 (Dependency) N/A
2774926_[0-7] q_fcd3_forecast_d3_2026121200 short PENDING 0:00 3:00:00 (Priority) gres/gpu:1
2774927_7 q_fcd3_forecast_d3_2026121200_post short PENDING 0:00 8:00:00 (Dependency) N/A
2774927_6 q_fcd3_forecast_d3_2026121200_post short PENDING 0:00 8:00:00 (Dependency) N/A
2774927_5 q_fcd3_forecast_d3_2026121200_post short PENDING 0:00 8:00:00 (Dependency) N/A
2774927_4 q_fcd3_forecast_d3_2026121200_post short PENDING 0:00 8:00:00 (Dependency) N/A
2774927_3 q_fcd3_forecast_d3_2026121200_post short PENDING 0:00 8:00:00 (Dependency) N/A
2774927_2 q_fcd3_forecast_d3_2026121200_post short PENDING 0:00 8:00:00 (Dependency) N/A
2774927_1 q_fcd3_forecast_d3_2026121200_post short PENDING 0:00 8:00:00 (Dependency) N/A
2774927_0 q_fcd3_forecast_d3_2026121200_post short PENDING 0:00 8:00:00 (Dependency) N/A
2775419 flood_queue short PENDING 0:00 20:00 (BeginTime) N/A
2775309 q_diag_cpufault_mass_cfl35 short RUNNING 0:20 30:00 compute-2-06 N/A
array tasks expanded: 50, job records: 29
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2770204 short     mgeldokl      66278          0       4912      60361          6       1000
        2770205 short     mgeldokl      66278          0       4912      60361          6       1000
        2770206 short     mgeldokl      66278          0       4912      60361          6       1000
        2770207 short     mgeldokl      66278          0       4912      60361          6       1000
        2770208 short     mgeldokl      66278          0       4912      60361          6       1000
        2770209 short     mgeldokl      66278          0       4912      60361          6       1000
        2770210 short     mgeldokl      66278          0       4912      60361          6       1000
        2770211 short     mgeldokl      66278          0       4912      60361          6       1000
        2770212 short     mgeldokl      66278          0       4912      60361          6       1000
        2771879 short     mgeldokl      65678          0       4312      60361          6       1000
        2771880 short     mgeldokl      65678          0       4312      60361          6       1000
        2771881 short     mgeldokl      65678          0       4312      60361          6       1000
        2771882 short     mgeldokl      65678          0       4312      60361          6       1000
        2774299 short     mgeldokl      64475          0       3109      60361          6       1000
        2774300 short     mgeldokl      64475          0       3109      60361          6       1000
        2774301 short     mgeldokl      64475          0       3109      60361          6       1000
        2774302 short     mgeldokl      64475          0       3109      60361          6       1000
        2774303 short     mgeldokl      64475          0       3109      60361          6       1000
        2774304 short     mgeldokl      64475          0       3109      60361          6       1000
        2774305 short     mgeldokl      64475          0       3109      60361          6       1000
        2774306 short     mgeldokl      64475          0       3109      60361          6       1000
        2774307 short     mgeldokl      64475          0       3109      60361          6       1000
        2774926 short     mgeldokl      62674          0       1308      60361          6       1000
        2774927 short     mgeldokl      62674          0       1308      60361          6       1000
        2774928 short     mgeldokl      62674          0       1308      60361          6       1000
        2774929 short     mgeldokl      62674          0       1308      60361          6       1000
        2774930 short     mgeldokl      62674          0       1308      60361          6       1000
        2774931 short     mgeldokl      62674          0       1308      60361          6       1000
        2774932 short     mgeldokl      62674          0       1308      60361          6       1000
        2774933 short     mgeldokl      62674          0       1308      60361          6       1000
        2774934 short     mgeldokl      62674          0       1308      60361          6       1000
        2775419 short     mgeldokl      61471          0        105      60361          5       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G down*
      3 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G allocated
      1 gpu-4-14 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G down*
      7 aswin-02 EPYC-7543 (null) reserved
      3 compute-2-01 EPYC-7543,AMD (null) allocated
      5 compute-2-02 EPYC-7543,AMD (null) mixed
      1 compute-3-05 EPYC-9654,AMD (null) allocated
      7 compute-3-01 EPYC-9654,AMD (null) mixed
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G mixed-
      2 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G mixed-
      3 compute-4-01 Intel,6767P (null) allocated
      4 compute-4-02 Intel,6767P (null) mixed
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G reserved
      2 gpu-5-28 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G allocated
      1 gpu-5-24 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G drained
      1 gpu-5-43 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed
      8 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed-
      1 gpu-6-17 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G drained
     19 gpu-6-01 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed-
      1 gpu-3-01 V100 gpu:V100:10(S:0-1),gpumem:no_consume:32G drained
      1 $ sinfo -N -p short -o %N %f %G %T --noheader
$ squeue -p short -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2413510 ttjokro 173736 N/A DependencyNeverSatisfied
2589697 zhuang5 157980 N/A Dependency
2210407 zhuang5 157980 N/A DependencyNeverSatisfied
2210346 zhuang5 157980 N/A DependencyNeverSatisfied
2422034 bluitel 145429 N/A DependencyNeverSatisfied
2684774 vajagadeesh 116470 N/A DependencyNeverSatisfied
2691966 vajagadeesh 109903 N/A DependencyNeverSatisfied
2692331 vajagadeesh 109662 N/A DependencyNeverSatisfied
2694798 vajagadeesh 107994 N/A DependencyNeverSatisfied
2426714 aakarande 107227 N/A DependencyNeverSatisfied
2426715 aakarande 107225 N/A Dependency
2426647 aakarande 107225 N/A DependencyNeverSatisfied
2618167_7 rvwani 85639 gres/gpu:4 Priority
2618167_1 rvwani 85637 gres/gpu:4 Priority
2716979_[0-5] pgundu 85494 gres/gpu:H200:1 Priority
2618870 oiguest 82101 gres/gpu:1 Dependency
2618869 oiguest 82101 gres/gpu:1 Dependency
2618868 oiguest 82101 gres/gpu:1 Dependency
2618867 oiguest 82101 gres/gpu:1 Dependency
2618866 oiguest 82101 gres/gpu:1 DependencyNeverSatisfied
2768830 mttimko 79214 N/A Dependency
2768829 mttimko 79214 N/A DependencyNeverSatisfied
2768827 mttimko 79214 N/A Dependency
2768826 mttimko 79214 N/A DependencyNeverSatisfied
2768825_[1-54%28] mttimko 79212 N/A DependencyNeverSatisfied
2768835 mttimko 79211 N/A DependencyNeverSatisfied
2768833 mttimko 79211 N/A DependencyNeverSatisfied
2768831 mttimko 79211 N/A DependencyNeverSatisfied
2768828 mttimko 79211 N/A DependencyNeverSatisfied
2725681_[0-19] adfield 78400 gres/gpu:A100:1 DependencyNeverSatisfied
2725682 adfield 78400 N/A DependencyNeverSatisfied
2670686_0 rvwani 70104 gres/gpu:4 Priority
2775246 jchang2 69337 gres/gpu:1,gres/gpumem:80G Dependency
2775245 jchang2 69337 gres/gpu:1,gres/gpumem:80G Dependency
2725335 ajamali 67748 gres/gpu:H200:1 Priority
2726176 ajamali 67132 gres/gpu:H200:1 Priority
2726959 ajamali 66803 gres/gpu:H200:1 Priority
2727233 ajamali 66652 gres/gpu:H200:1 Priority
2770204_[0-7] mgeldokla 66278 gres/gpu:1 Priority
2770205_7 mgeldokla 66278 N/A Dependency
2770205_6 mgeldokla 66278 N/A Dependency
2770205_5 mgeldokla 66278 N/A Dependency
2770205_4 mgeldokla 66278 N/A Dependency
2770205_3 mgeldokla 66278 N/A Dependency
2770205_2 mgeldokla 66278 N/A Dependency
2770205_1 mgeldokla 66278 N/A Dependency
2770205_0 mgeldokla 66278 N/A Dependency
2774299_[0-7] mgeldokla 64475 gres/gpu:1 Priority
2774300_7 mgeldokla 64475 N/A Dependency
2774300_6 mgeldokla 64475 N/A Dependency
2774300_5 mgeldokla 64475 N/A Dependency
2774300_4 mgeldokla 64475 N/A Dependency
2774300_3 mgeldokla 64475 N/A Dependency
2774300_2 mgeldokla 64475 N/A Dependency
2774300_1 mgeldokla 64475 N/A Dependency
2774300_0 mgeldokla 64475 N/A Dependency
2774531 yzhao19 63538 gres/gpu:H200:1 Priority
2774530 yzhao19 63538 gres/gpu:H200:1 Priority
2774532 yzhao19 63537 N/A Dependency
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2768836 mttimko 88210 N/A Dependency
2755315 egsmith 64434 gres/gpu:V100:1 Nodes required for job are DOWN, DRAINED or reserved for jobs in higher priority partitions
2734654 qli7 29332 gres/gpu:H200:1 Priority
2773181 dsingh1 17858 gres/gpu:1,gres/gpumem:8G QOSMaxGRESPerUser
2774556 kle6 17805 gres/gpu:1 Dependency
2774476 dsingh1 16847 gres/gpu:1,gres/gpumem:40G Dependency
2774953 kle6 16550 N/A Dependency
2751495 dsingh1 5319 N/A Dependency
2751494_[10-11] dsingh1 1 gres/gpu:1,gres/gpumem:24G QOSMaxGRESPerUser
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
     33 N/A compute-3-06
     16 N/A compute-4-06
     16 N/A compute-3-08
     14 N/A compute-3-01
     13 N/A compute-4-05
     12 N/A gpu-5-44
     12 N/A gpu-5-28
     11 N/A compute-4-08
     10 N/A compute-3-07
     10 N/A compute-2-06
      9 N/A compute-4-02
      9 N/A compute-3-04
      8 N/A gpu-5-23
      7 N/A compute-2-08
      7 N/A compute-2-03
      6 N/A gpu-5-42
      6 N/A compute-2-05
      5 N/A compute-2-07
      5 N/A compute-2-04
      5 N/A compute-2-01
      4 N/A gpu-5-41
      4 N/A gpu-5-26
      4 N/A compute-4-01
      4 N/A compute-3-05
      3 gres/gpu:H200:1 gpu-5-32
      3 gres/gpu:1 gpu-5-41
      3 gres/gpu:1 gpu-5-28
      3 gres/gpu:1 gpu-5-25
      3 gres/gpu:1 gpu-5-22
      3 gres/gpu:1 gpu-5-21
$ sinfo -p short -N -o %N %G %C %T --noheader
aswin-02 (null) 0/64/0/64 reserved
aswin-03 (null) 0/64/0/64 reserved
aswin-04 (null) 0/64/0/64 reserved
aswin-05 (null) 0/64/0/64 reserved
aswin-06 (null) 0/64/0/64 reserved
aswin-07 (null) 0/64/0/64 reserved
aswin-08 (null) 0/64/0/64 reserved
compute-2-01 (null) 64/0/0/64 allocated
compute-2-02 (null) 49/15/0/64 mixed
compute-2-03 (null) 58/6/0/64 mixed
compute-2-04 (null) 48/16/0/64 mixed
compute-2-05 (null) 64/0/0/64 allocated
compute-2-06 (null) 64/0/0/64 allocated
compute-2-07 (null) 56/8/0/64 mixed
compute-2-08 (null) 47/17/0/64 mixed
compute-3-01 (null) 117/75/0/192 mixed
compute-3-02 (null) 128/64/0/192 mixed
compute-3-03 (null) 162/30/0/192 mixed
compute-3-04 (null) 184/8/0/192 mixed
compute-3-05 (null) 192/0/0/192 allocated
compute-3-06 (null) 191/1/0/192 mixed
compute-3-07 (null) 184/8/0/192 mixed
compute-3-08 (null) 118/74/0/192 mixed
compute-4-01 (null) 128/0/0/128 allocated
compute-4-02 (null) 116/12/0/128 mixed
compute-4-03 (null) 128/0/0/128 allocated
compute-4-05 (null) 104/24/0/128 mixed
compute-4-06 (null) 99/29/0/128 mixed
compute-4-07 (null) 128/0/0/128 allocated
compute-4-08 (null) 126/2/0/128 mixed
gpu-3-01 gpu:V100:10(S:0-1),gpumem:no_consume:32G 0/0/80/80 drained
gpu-4-11 gpu:A100:4,gpumem:no_consume:80G 64/0/0/64 allocated
gpu-4-12 gpu:A100:4,gpumem:no_consume:80G 64/0/0/64 allocated
gpu-4-14 gpu:A100:4,gpumem:no_consume:80G 0/0/64/64 down*
gpu-4-15 gpu:A100:4,gpumem:no_consume:80G 64/0/0/64 allocated
gpu-5-11 gpu:H100:4(S:0-1),gpumem:no_consume:80G 16/112/0/128 mixed-
gpu-5-21 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 40/56/0/96 mixed-
gpu-5-22 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 56/40/0/96 mixed-
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 72/24/0/96 mixed-
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 drained
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 50/46/0/96 mixed-
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 60/36/0/96 mixed-
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 40/56/0/96 mixed-
gpu-5-28 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96/0/0/96 allocated
gpu-5-31 gpu:H200:8(S:0-1),gpumem:no_consume:141G 32/96/0/128 mixed-
gpu-5-32 gpu:H200:8(S:0-1),gpumem:no_consume:141G 44/84/0/128 mixed-
gpu-5-41 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 82/14/0/96 mixed-
gpu-5-42 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 92/4/0/96 mixed-
gpu-5-43 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 88/8/0/96 mixed
gpu-5-44 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96/0/0/96 allocated
gpu-6-01 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-02 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 88/8/0/96 mixed-
gpu-6-03 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-04 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-05 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-06 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed-
gpu-6-07 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed-
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 24/72/0/96 mixed-
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 88/8/0/96 mixed-
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 24/72/0/96 mixed-
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-14 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-15 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 drained
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 4/92/0/96 mixed-
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 0/96/0/96 reserved
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 0/0/112/112 down*
```

## tail $LF_WORK/run_aug2021_proto_fg_W1_2m_barec_cfl35/results/res.mass

```
$ tail -n 400 /home/mgeldokla/scratch/lisflood/run_aug2021_proto_fg_W1_2m_barec_cfl35/results/res.mass
Time         Tstep      MinTstep   NumTsteps    Area         Vol         Qin         Hds        Qout          Qerror       Verror       Rain-(Inf+Evap)
0.437        0.4367     1.0000     1            68156.0000   15522.3676  4.360       0.000      4.840            -0.0004      -0.1131       0.0000
300.082      0.2123     0.1491     1429        105132.0000   16004.0937  3.824       0.000      3.104            -1.0952    -328.5616       0.0000
600.119      0.2379     0.1491     2895        101848.0000   16112.0963  3.287       0.000      3.586            -0.1685     -50.5425       0.0000
900.166      0.2324     0.1491     4244         97688.0000   15923.4880  2.750       0.000      3.646            -0.0243      -7.2769       0.0000
1200.230     0.2342     0.1491     5531         91684.0000   15644.4494  2.213       0.000      3.169            -0.0000      -0.0000       0.0000
1500.010     0.2338     0.1491     6811         86820.0000   15354.1827  1.677       0.000      2.665            -0.0000      -0.0000       0.0000
1800.021     0.2184     0.1491     8097         81812.0000   15045.4304  1.140       0.000      2.204            -0.0000      -0.0000       0.0000
2100.057     0.2362     0.1491     9469         77712.0000   14508.1061  1.097       0.000      2.226            -0.1073     -32.1815       0.0000
2400.217     0.2372     0.1491     10667        74860.0000   14257.6431  1.053       0.000      1.834            -0.0160      -4.7868       0.0000
2700.269     0.2886     0.1491     11840        72588.0000   14060.7085  1.010       0.000      1.592            -0.0180      -5.4010       0.0000
3000.177     0.2631     0.1491     13005        70588.0000   13898.5959  0.967       0.000      1.441            -0.0149      -4.4560       0.0000
3300.196     0.2859     0.1491     14169        68720.0000   13765.1625  0.923       0.000      1.428            -0.0179      -5.3837       0.0000
3600.124     0.2456     0.1491     15317        67096.0000   13641.2578  0.880       0.000      1.246            -0.0259      -7.7556       0.0000
3900.056     0.2298     0.1491     16456        64704.0000   13539.3252  0.880       0.000      1.196            -0.0162      -4.8707       0.0000
4200.248     0.2882     0.1491     17597        63152.0000   13453.6630  0.880       0.000      1.203            -0.0105      -3.1426       0.0000
4500.176     0.3029     0.1491     18723        61324.0000   13367.8100  0.880       0.000      1.072            -0.0114      -3.4343       0.0000
4800.054     0.2961     0.1491     19856        60816.0000   13303.2159  0.880       0.000      1.114            -0.0128      -3.8306       0.0000
5100.246     0.2556     0.1491     21001        60132.0000   13240.2211  0.880       0.000      1.015            -0.0135      -4.0408       0.0000
5400.028     0.2716     0.1491     22139        58836.0000   13177.3815  0.880       0.000      1.108            -0.0145      -4.3380       0.0000
5700.106     0.2319     0.1491     23276        58308.0000   13127.4566  0.887       0.000      1.037            -0.0163      -4.8894       0.0000
6000.141     0.2466     0.1491     24414        58272.0000   13077.9746  0.893       0.000      1.146            -0.0060      -1.8009       0.0000
6300.014     0.2299     0.1491     25557        58184.0000   13031.6065  0.900       0.000      1.097            -0.0163      -4.8834       0.0000
6600.075     0.2478     0.1491     26708        58088.0000   12989.5998  0.907       0.000      1.093            -0.0136      -4.0752       0.0000
6900.207     0.2889     0.1491     27860        57968.0000   12940.4249  0.913       0.000      1.084            -0.0138      -4.1401       0.0000
7200.239     0.2478     0.1491     29015        57512.0000   12906.2895  0.920       0.000      1.014            -0.0183      -5.5032       0.0000
7500.192     0.2830     0.1491     30162        56804.0000   12880.8567  0.913       0.000      1.029            -0.0239      -7.1699      25.7837
7800.133     0.2212     0.1491     31316        56644.0000   12882.5053  0.907       0.000      1.151            -0.0237      -7.1230      51.5663
8100.159     0.2561     0.1491     32473        56196.0000   12860.5705  0.900       0.000      1.112            -0.0152      -4.5460      77.3562
8400.020     0.2663     0.1491     33613        55448.0000   12847.7156  0.893       0.000      0.961            -0.0139      -4.1565     103.1319
8700.086     0.2570     0.1491     34757        54424.0000   12829.8798  0.887       0.000      1.123            -0.0150      -4.4888     128.9253
9000.032     0.2763     0.1491     35901        54436.0000   12826.3638  0.880       0.000      1.057            -0.0105      -3.1364     154.7083
9300.094     0.2567     0.1491     37050        54452.0000   12816.9480  0.867       0.000      1.004            -0.0188      -5.6317     180.5013
9600.144     0.2769     0.1491     38182        54432.0000   12795.8934  0.853       0.000      1.055            -0.0168      -5.0470     206.2933
9900.195     0.2330     0.1491     39309        54448.0000   12788.7163  0.840       0.000      1.046            -0.0118      -3.5315     232.0854
10200.017    0.2686     0.1491     40445        54468.0000   12779.8981  0.827       0.000      0.876            -0.0114      -3.4156     257.8578
10500.095    0.2687     0.1491     41588        54496.0000   12765.2002  0.813       0.000      0.933            -0.0096      -2.8769     283.6521
10800.199    0.2302     0.1491     42725        54512.0000   12753.0890  0.800       0.000      1.006            -0.0236      -7.0651     309.4488
11100.184    0.2400     0.1491     43847        54520.0000   12749.4369  0.790       0.000      0.848            -0.0075      -2.2628     347.9969
11400.200    0.2597     0.1491     44971        54504.0000   12747.7052  0.780       0.000      0.892            -0.0037      -1.1184     386.5490
11700.265    0.3007     0.1491     46087        54516.0000   12748.9071  0.770       0.000      0.968            -0.0081      -2.4409     425.1073
12000.175    0.2635     0.1491     47202        54524.0000   12750.4582  0.760       0.000      0.816            -0.0143      -4.2936     463.6458
12300.099    0.2898     0.1491     48318        54532.0000   12746.6845  0.750       0.000      0.929            -0.0130      -3.8934     502.1860
12600.205    0.2297     0.1491     49427        54592.0000   12747.3710  0.740       0.000      0.899            -0.0144      -4.3096     540.7497
12900.031    0.2675     0.1491     50533        54768.0000   12748.6802  0.733       0.000      0.856            -0.0076      -2.2697     579.2774
13200.189    0.2498     0.1491     51648        55312.0000   12750.0858  0.727       0.000      0.920            -0.0107      -3.2027     617.8477
13500.251    0.2585     0.1491     52754        56152.0000   12745.8473  0.720       0.000      0.908            -0.0125      -3.7499     656.4056
13800.263    0.3121     0.1491     53854        56684.0000   12740.2693  0.713       0.000      0.790            -0.0095      -2.8568     694.9572
14100.087    0.2898     0.1491     54954        57612.0000   12738.1921  0.707       0.000      0.884            -0.0135      -4.0351     733.4845
14400.015    0.2855     0.1491     56045        58360.0000   12731.3571  0.700       0.000      0.790            -0.0118      -3.5253     772.0254
14700.071    0.2882     0.1491     57148        86608.0000   15197.7976  0.783       0.000      0.923            -0.0081      -2.4374    3282.7711
15000.011    0.2837     0.1491     58279       102060.0000   17635.1129  0.867       0.000      1.196            -0.0180      -5.4075    5792.5443
15300.011    0.2379     0.1491     59437       119428.0000   20041.7057  0.950       0.000      1.327            -0.0234      -7.0235    8302.8230
15600.004    0.2773     0.1491     60619       156244.0000   22420.4067  1.033       0.000      1.614            -0.0227      -6.8141   10813.0467
15900.070    0.2527     0.1491     61827       202864.0000   24766.7563  1.117       0.000      1.817            -0.0112      -3.3579   13323.8719
16200.202    0.2500     0.1491     63054       247120.0000   27068.0441  1.200       0.000      1.971            -0.0237      -7.0964   15835.2524
16500.133    0.2286     0.1491     64306       285700.0000   29347.9359  1.393       0.000      2.436            -0.0260      -7.8146   18344.9546
16800.144    0.2100     0.1491     65591       317252.0000   31599.9033  1.587       0.000      2.481            -0.0429     -12.8642   20855.3238
17100.024    0.2225     0.1491     66914       343784.0000   33793.4617  1.780       0.000      3.184            -0.0391     -11.7353   23364.5987
17400.057    0.2033     0.1491     68268       366636.0000   35940.4000  1.973       0.000      3.279            -0.0905     -27.1366   25875.1483
17700.184    0.1958     0.1491     69644       386828.0000   38032.5301  2.167       0.000      3.521            -0.0725     -21.7403   28386.4951
18000.090    0.2134     0.1491     71058       405004.0000   40102.0964  2.360       0.000      4.030            -0.0860     -25.8112   30895.9804
18300.195    0.2387     0.1491     72502       457704.0000   44500.3047  2.687       0.000      4.629            -0.1225     -36.7444   35784.6600
18600.060    0.1775     0.1491     73978       520716.0000   48804.9409  3.013       0.000      5.232            -0.1440     -43.2104   40669.4208
18900.156    0.1947     0.1491     75480       578636.0000   53032.7690  3.340       0.000      5.886            -0.2094     -62.8233   45557.9368
19200.159    0.2290     0.1491     77007       629772.0000   57179.5745  3.667       0.000      6.565            -0.1771     -53.1186   50444.9465
19500.032    0.2184     0.1491     78565       674552.0000   61255.8916  3.993       0.000      6.744            -0.2209     -66.2575   55329.8512
19800.156    0.1757     0.1491     80161       715064.0000   65279.2850  4.320       0.000      7.406            -0.1970     -59.1006   60218.8323
20100.080    0.1896     0.1491     81769       750272.0000   69231.9186  4.813       0.000      8.693            -0.1444     -43.3268   65104.5477
20400.018    0.2138     0.1491     83397       780096.0000   73089.2480  5.306       0.000      9.223            -0.2074     -62.2136   69990.5043
20700.159    0.1792     0.1491     85046       803572.0000   76960.4268  5.800       0.000      9.491            -0.1881     -56.4372   74879.7551
21000.087    0.1579     0.1491     86721       822916.0000   80756.1883  6.293       0.000      10.169           -0.3095     -92.8650   79765.5371
21300.180    0.2026     0.1491     88405       838640.0000   84471.7204  6.787       0.000      10.487           -0.2107     -63.2103   84654.0140
21600.032    0.2019     0.1481     90107       852668.0000   88141.4808  7.280       0.000      11.418           -0.2467     -74.0075   89538.5696
21900.002    0.1808     0.1476     91818       776208.0000   86959.0468  7.616       0.000      11.556           -0.2808     -84.2529   89538.5696
22200.125    0.1813     0.1456     93544       705568.0000   85895.5335  7.953       0.000      11.379           -0.2477     -74.3020   89538.5696
22500.020    0.1691     0.1456     95287       648100.0000   84930.9425  8.290       0.000      11.794           -0.2727     -81.8250   89538.5696
22800.108    0.2004     0.1451     97032       601912.0000   84014.0684  8.627       0.000      11.839           -0.2662     -79.8480   89538.5696
23100.141    0.1926     0.1437     98777       560240.0000   83124.4859  8.963       0.000      11.897           -0.2394     -71.8080   89538.5696
23400.032    0.1831     0.1437     100535      523336.0000   82351.9842  9.300       0.000      12.788           -0.2468     -74.0405   89538.5696
23700.125    0.1993     0.1437     102297      492732.0000   81587.1465  9.443       0.000      12.166           -0.2158     -64.7480   89538.5696
24000.036    0.1544     0.1435     104062      467468.0000   80861.9919  9.587       0.000      12.275           -0.2922     -87.6511   89538.5696
24300.021    0.1825     0.1427     105832      444664.0000   80138.0925  9.730       0.000      12.920           -0.2781     -83.4331   89538.5696
24600.107    0.1810     0.1414     107602      424348.0000   79444.9946  9.873       0.000      12.440           -0.2811     -84.3345   89538.5696
24900.098    0.1541     0.1414     109378      407048.0000   78780.4246  10.017      0.000      12.855           -0.2642     -79.2575   89538.5696
25200.139    0.1937     0.1414     111155      391604.0000   78113.5441  10.160      0.000      12.630           -0.3039     -91.1559   89538.5696
25500.074    0.1812     0.1414     112930      377692.0000   77460.1979  10.430      0.000      12.886           -0.2369     -71.0662   89538.5696
25800.095    0.1915     0.1414     114708      364652.0000   76877.2467  10.700      0.000      12.973           -0.2550     -76.4887   89538.5696
26100.007    0.1601     0.1414     116480      352652.0000   76293.1968  10.970      0.000      13.118           -0.2540     -76.2010   89538.5696
26400.056    0.1907     0.1414     118268      342184.0000   75746.4506  11.240      0.000      13.338           -0.2919     -87.5803   89538.5696
26700.052    0.1471     0.1413     120058      332928.0000   75192.0387  11.510      0.000      13.423           -0.2146     -64.3824   89538.5696
27000.027    0.1516     0.1413     121844      324488.0000   74651.8304  11.780      0.000      13.638           -0.2489     -74.6667   89538.5696
27300.129    0.1589     0.1410     123628      316396.0000   74125.2057  12.093      0.000      13.763           -0.2465     -73.9591   89538.5696
27600.062    0.1574     0.1410     125417      309016.0000   73632.3217  12.407      0.000      14.024           -0.3327     -99.8043   89538.5696
27900.113    0.1589     0.1403     127216      302520.0000   73199.8979  12.720      0.000      14.562           -0.3507    -105.2225   89538.5696
28200.093    0.1643     0.1403     129016      296648.0000   72769.3199  13.033      0.000      14.582           -0.2999     -89.9785   89538.5696
28500.004    0.1872     0.1403     130819      291160.0000   72385.1908  13.346      0.000      14.619           -0.2598     -77.9349   89538.5696
28800.081    0.1850     0.1399     132629      286200.0000   72022.0356  13.660      0.000      14.819           -0.2535     -76.0572   89538.5696
29100.039    0.1574     0.1399     134440      281348.0000   71630.6356  13.833      0.000      15.187           -0.3641    -109.2165   89538.5696
29400.068    0.1574     0.1399     136256      276496.0000   71262.8550  14.007      0.000      15.622           -0.3555    -106.6520   89538.5696
29700.031    0.1567     0.1383     138070      271544.0000   70873.1565  14.180      0.000      15.516           -0.3219     -96.5625   89538.5696
30000.098    0.1643     0.1383     139887      267228.0000   70539.3751  14.353      0.000      15.677           -0.2617     -78.5062   89538.5696
30300.136    0.1478     0.1383     141713      262820.0000   70234.0857  14.527      0.000      15.884           -0.3096     -92.8911   89538.5696
30600.087    0.1485     0.1364     143541      258732.0000   69961.8790  14.700      0.000      16.117           -0.3452    -103.5744   89538.5696
30900.006    0.1608     0.1364     145371      254840.0000   69632.9679  14.833      0.000      16.285           -0.3664    -109.9158   89538.5696
31200.174    0.1917     0.1364     147198      250964.0000   69367.7279  14.967      0.000      15.802           -0.3349    -100.4843   89538.5696
31500.121    0.1472     0.1364     149027      247328.0000   69107.2425  15.100      0.000      16.300           -0.3102     -93.0465   89538.5696
31800.002    0.1750     0.1364     150863      244360.0000   68902.6066  15.233      0.000      16.970           -0.3499    -104.9806   89538.5696
32100.142    0.1652     0.1364     152697      241132.0000   68643.3182  15.367      0.000      16.709           -0.3247     -97.3953   89538.5696
32400.166    0.1723     0.1364     154536      238468.0000   68445.5953  15.500      0.000      16.425           -0.2793     -83.7860   89538.5696
32700.165    0.1879     0.1364     156377      235612.0000   68261.5563  15.660      0.000      16.767           -0.3538    -106.1538   89538.5696
33000.042    0.1461     0.1364     158217      233100.0000   68062.9985  15.820      0.000      16.497           -0.3776    -113.2695   89538.5696
33300.041    0.1671     0.1361     160061      230640.0000   67901.4440  15.980      0.000      17.062           -0.3423    -102.6861   89538.5696
33600.164    0.1775     0.1360     161909      228500.0000   67755.7605  16.140      0.000      16.756           -0.3573    -107.1809   89538.5696
33900.044    0.1883     0.1355     163757      226528.0000   67670.0395  16.300      0.000      17.150           -0.3330     -99.8988   89538.5696
34200.176    0.1833     0.1355     165614      224200.0000   67553.7170  16.460      0.000      17.161           -0.3693    -110.7833   89538.5696
34500.013    0.1645     0.1355     167461      222208.0000   67449.7997  16.703      0.000      17.930           -0.3013     -90.3971   89538.5696
34800.155    0.1809     0.1355     169317      220432.0000   67387.3635  16.947      0.000      17.625           -0.3561    -106.8222   89538.5696
35100.113    0.1441     0.1341     171176      218620.0000   67323.9649  17.190      0.000      17.497           -0.3588    -107.6455   89538.5696
35400.067    0.1499     0.1341     173036      217392.0000   67295.1940  17.433      0.000      17.926           -0.4032    -120.9516   89538.5696
35700.150    0.1536     0.1341     174902      216564.0000   67305.6566  17.677      0.000      18.194           -0.3536    -106.0785   89538.5696
36000.086    0.1584     0.1341     176770      216328.0000   67312.7797  17.920      0.000      18.094           -0.3684    -110.5227   89538.5696
36300.122    0.1520     0.1340     178642      215352.0000   67361.2181  18.380      0.000      18.696           -0.3380    -101.3867   89538.5696
36600.117    0.1852     0.1340     180517      214112.0000   67439.0851  18.840      0.000      19.054           -0.3544    -106.3265   89538.5696
36900.143    0.1677     0.1340     182403      212988.0000   67582.0925  19.300      0.000      19.292           -0.3858    -115.7534   89538.5696
37200.101    0.1690     0.1340     184293      211716.0000   67704.6480  19.760      0.000      19.553           -0.4050    -121.5058   89538.5696
37500.111    0.1659     0.1321     186190      210408.0000   67904.1904  20.220      0.000      20.277           -0.3885    -116.5532   89538.5696
37800.058    0.1824     0.1320     188082      209056.0000   68072.9949  20.680      0.000      20.567           -0.3504    -105.1217   89538.5696
38100.021    0.1502     0.1320     189984      207816.0000   68339.0168  21.336      0.000      20.916           -0.3495    -104.8620   89538.5696
38400.109    0.1501     0.1309     191891      206680.0000   68630.2458  21.993      0.000      21.249           -0.3432    -102.9465   89538.5696
38700.145    0.1541     0.1309     193808      205776.0000   68931.7790  22.650      0.000      22.028           -0.3551    -106.5244   89538.5696
39000.044    0.1563     0.1292     195731      204876.0000   69264.0036  23.306      0.000      23.024           -0.3490    -104.6866   89538.5696
39300.100    0.1494     0.1292     197658      204120.0000   69622.9618  23.963      0.000      23.263           -0.3520    -105.5872   89538.5696
39600.125    0.1588     0.1292     199595      203784.0000   69989.2617  24.620      0.000      23.632           -0.3999    -119.9565   89538.5696
39900.149    0.1505     0.1292     201535      203160.0000   70364.7985  25.107      0.000      24.015           -0.4340    -130.2088   89538.5696
40200.108    0.1545     0.1292     203483      202564.0000   70773.8709  25.593      0.000      24.389           -0.4561    -136.8423   89538.5696
40500.007    0.1589     0.1292     205432      202004.0000   71197.4606  26.080      0.000      25.205           -0.3490    -104.6981   89538.5696
40800.062    0.1769     0.1292     207383      201640.0000   71690.5387  26.566      0.000      24.998           -0.3693    -110.7985   89538.5696
41100.118    0.1400     0.1292     209341      201712.0000   72214.0813  27.053      0.000      25.585           -0.4661    -139.8186   89538.5696
41400.076    0.1694     0.1285     211295      201736.0000   72723.8672  27.540      0.000      25.989           -0.3894    -116.8124   89538.5696
41700.009    0.1542     0.1285     213253      201844.0000   73245.5573  27.733      0.000      26.014           -0.4010    -120.3075   89538.5696
42000.158    0.1721     0.1285     215221      201544.0000   73828.5446  27.927      0.000      26.783           -0.4277    -128.3177   89538.5696
42300.024    0.1394     0.1285     217183      201220.0000   74396.4324  28.120      0.000      26.351           -0.4079    -122.3653   89538.5696
42600.086    0.1607     0.1285     219146      200808.0000   74972.8266  28.313      0.000      26.925           -0.3632    -108.9677   89538.5696
42900.108    0.1356     0.1285     221114      200372.0000   75511.5467  28.507      0.000      26.953           -0.3882    -116.4692   89538.5696
43200.124    0.1490     0.1277     223086      199976.0000   76105.5246  28.700      0.000      27.135           -0.4138    -124.1353   89538.5696
43500.102    0.1530     0.1277     225060      199616.0000   76701.2660  28.647      0.000      27.186           -0.4271    -128.1161   89538.5696
43800.003    0.1623     0.1277     227029      199196.0000   77268.5900  28.593      0.000      27.168           -0.3683    -110.4815   89538.5696
44100.034    0.1408     0.1277     228995      198724.0000   77823.2565  28.540      0.000      26.852           -0.2615     -78.4443   89538.5696
44400.105    0.1461     0.1277     230966      198268.0000   78318.0446  28.487      0.000      27.105           -0.3408    -102.2377   89538.5696
44700.083    0.1389     0.1266     232935      197896.0000   78790.7067  28.433      0.000      27.000           -0.4449    -133.4818   89538.5696
45000.095    0.1657     0.1266     234905      197580.0000   79282.3403  28.380      0.000      26.956           -0.4255    -127.6354   89538.5696
45300.044    0.1526     0.1266     236874      197092.0000   79738.3362  28.180      0.000      26.862           -0.3777    -113.3129   89538.5696
45600.083    0.1776     0.1266     238841      196872.0000   80143.2160  27.980      0.000      28.192           -0.4282    -128.4618   89538.5696
45900.010    0.1576     0.1266     240809      196640.0000   80507.8155  27.780      0.000      27.173           -0.4352    -130.5506   89538.5696
46200.086    0.1761     0.1266     242771      196532.0000   80826.8228  27.580      0.000      27.318           -0.4359    -130.7604   89538.5696
46500.137    0.1531     0.1266     244735      195960.0000   81089.5314  27.380      0.000      26.693           -0.3905    -117.1510   89538.5696
46800.094    0.1345     0.1266     246699      195228.0000   81379.9020  27.180      0.000      26.764           -0.3824    -114.7206   89538.5696
47100.137    0.1522     0.1266     248658      194536.0000   81559.4195  26.910      0.000      26.503           -0.4035    -121.0492   89538.5696
47400.080    0.1547     0.1266     250615      193988.0000   81640.6179  26.640      0.000      26.440           -0.3873    -116.1859   89538.5696
47700.027    0.1670     0.1266     252577      193304.0000   81703.1285  26.370      0.000      26.451           -0.4355    -130.6459   89538.5696
48000.115    0.1446     0.1266     254541      192560.0000   81660.5024  26.100      0.000      26.353           -0.4696    -140.8834   89538.5696
48300.002    0.1540     0.1266     256496      191908.0000   81552.3372  25.830      0.000      27.147           -0.3752    -112.5595   89538.5696
48600.031    0.1717     0.1266     258453      191240.0000   81453.7501  25.560      0.000      27.028           -0.4249    -127.4590   89538.5696
48900.122    0.1666     0.1266     260408      190632.0000   81242.3425  25.263      0.000      26.339           -0.4619    -138.5621   89538.5696
49200.085    0.1539     0.1266     262362      190128.0000   81027.0843  24.967      0.000      26.116           -0.3864    -115.9129   89538.5696
49500.106    0.1688     0.1266     264308      189488.0000   80776.2414  24.670      0.000      25.355           -0.3506    -105.1715   89538.5696
49800.045    0.1421     0.1266     266253      188880.0000   80491.9970  24.373      0.000      25.968           -0.3837    -115.1107   89538.5696
50100.044    0.1446     0.1266     268198      188316.0000   80144.6173  24.077      0.000      25.825           -0.4034    -121.0206   89538.5696
50400.028    0.1426     0.1266     270143      187684.0000   79765.7003  23.780      0.000      25.651           -0.3820    -114.5904   89538.5696
50700.122    0.1501     0.1266     272085      187048.0000   79402.6972  23.493      0.000      25.396           -0.3984    -119.5255   89538.5696
51000.012    0.1401     0.1266     274022      186452.0000   78974.7170  23.207      0.000      25.184           -0.4690    -140.6914   89538.5696
51300.133    0.1352     0.1266     275957      185840.0000   78561.9117  22.920      0.000      24.758           -0.3521    -105.6375   89538.5696
51600.125    0.1485     0.1266     277895      185340.0000   78154.8339  22.633      0.000      24.456           -0.3791    -113.7431   89538.5696
51900.006    0.1382     0.1266     279828      184728.0000   77719.5158  22.347      0.000      24.079           -0.3897    -116.9033   89538.5696
52200.032    0.1703     0.1266     281759      184012.0000   77257.2782  22.060      0.000      24.086           -0.3685    -110.5511   89538.5696
52500.030    0.1789     0.1266     283685      183364.0000   76769.6528  21.797      0.000      23.734           -0.3478    -104.3512   89538.5696
52800.002    0.1514     0.1266     285611      182624.0000   76288.8724  21.533      0.000      23.627           -0.3646    -109.3892   89538.5696
53100.035    0.1729     0.1266     287532      181808.0000   75775.0474  21.270      0.000      23.041           -0.3802    -114.0653   89538.5696
53400.026    0.1497     0.1266     289454      180988.0000   75328.4016  21.007      0.000      23.204           -0.4024    -120.7255   89538.5696
53700.096    0.1751     0.1266     291370      180252.0000   74826.0153  20.743      0.000      23.329           -0.3879    -116.3649   89538.5696
54000.061    0.1595     0.1266     293281      179620.0000   74294.7571  20.480      0.000      22.373           -0.3024     -90.7057   89538.5696
54300.054    0.1760     0.1266     295194      178776.0000   73747.9223  20.240      0.000      22.127           -0.3855    -115.6375   89538.5696
54600.123    0.1501     0.1266     297104      177876.0000   73246.5108  20.000      0.000      22.899           -0.3778    -113.3493   89538.5696
54900.171    0.1769     0.1266     299011      177204.0000   72680.9460  19.760      0.000      22.254           -0.4107    -123.2052   89538.5696
55200.070    0.1417     0.1266     300918      176572.0000   72105.6345  19.520      0.000      21.797           -0.4407    -132.2063   89538.5696
55500.114    0.1510     0.1266     302827      175888.0000   71517.0237  19.280      0.000      21.648           -0.4294    -128.8141   89538.5696
55800.069    0.1718     0.1266     304728      175092.0000   70915.6697  19.040      0.000      21.302           -0.3830    -114.8950   89538.5696
56100.067    0.1663     0.1266     306622      174220.0000   70383.9462  18.827      0.000      20.509           -0.2740     -82.2126   89538.5696
56400.028    0.1513     0.1266     308514      173564.0000   69909.6883  18.613      0.000      20.774           -0.3118     -93.5282   89538.5696
56700.127    0.1404     0.1266     310412      172872.0000   69377.0770  18.400      0.000      20.508           -0.3330     -99.8934   89538.5696
57000.128    0.1695     0.1266     312307      172112.0000   68874.9900  18.187      0.000      20.100           -0.3473    -104.1832   89538.5696
57300.108    0.1575     0.1266     314199      171456.0000   68366.1958  17.973      0.000      20.216           -0.3600    -107.9964   89538.5696
57600.114    0.1662     0.1266     316087      170664.0000   67827.7131  17.760      0.000      20.854           -0.4122    -123.6488   89538.5696
57900.061    0.1745     0.1266     317975      169928.0000   67297.1854  17.567      0.000      19.270           -0.3436    -103.0661   89538.5696
58200.070    0.1741     0.1266     319857      169148.0000   66787.4806  17.373      0.000      19.292           -0.3551    -106.5450   89538.5696
58500.059    0.1654     0.1266     321742      168400.0000   66348.8137  17.180      0.000      19.012           -0.3274     -98.2066   89538.5696
58800.041    0.1549     0.1266     323619      167704.0000   65876.6135  16.987      0.000      19.359           -0.3697    -110.9097   89538.5696
59100.041    0.1788     0.1266     325498      166984.0000   65411.4405  16.793      0.000      19.250           -0.3239     -97.1791   89538.5696
59400.061    0.1523     0.1266     327370      166128.0000   64909.8518  16.600      0.000      18.603           -0.3941    -118.2382   89538.5696
59700.022    0.1688     0.1266     329245      165340.0000   64438.8481  16.430      0.000      18.721           -0.3923    -117.6759   89538.5696
60000.113    0.1500     0.1266     331113      164596.0000   63985.8259  16.260      0.000      18.475           -0.3380    -101.3977   89538.5696
60300.074    0.1484     0.1266     332975      163848.0000   63512.8529  16.090      0.000      17.719           -0.3389    -101.6604   89538.5696
60600.088    0.1556     0.1266     334843      163268.0000   63060.1827  15.920      0.000      17.742           -0.3994    -119.8101   89538.5696
60900.154    0.1890     0.1266     336707      162592.0000   62567.3160  15.750      0.000      17.539           -0.3136     -94.0669   89538.5696
61200.112    0.1893     0.1266     338572      161952.0000   62066.0279  15.580      0.000      18.107           -0.3222     -96.6572   89538.5696
61500.052    0.1591     0.1266     340434      161272.0000   61573.9910  15.430      0.000      17.367           -0.3493    -104.7992   89538.5696
61800.065    0.1893     0.1266     342293      160568.0000   61067.4783  15.280      0.000      17.007           -0.3736    -112.0875   89538.5696
62100.112    0.1488     0.1266     344145      159892.0000   60601.8157  15.130      0.000      17.159           -0.3125     -93.7649   89538.5696
62400.104    0.1596     0.1266     345997      159124.0000   60149.2019  14.980      0.000      16.861           -0.3420    -102.6100   89538.5696
62700.135    0.1836     0.1266     347850      158532.0000   59703.0787  14.830      0.000      16.805           -0.4193    -125.7884   89538.5696
63000.106    0.1664     0.1266     349698      157744.0000   59239.1005  14.680      0.000      17.009           -0.3091     -92.7319   89538.5696
63300.048    0.1501     0.1266     351538      157020.0000   58750.8676  14.540      0.000      16.607           -0.2903     -87.0818   89538.5696
63600.049    0.1454     0.1266     353377      156196.0000   58295.5992  14.400      0.000      15.940           -0.2814     -84.4204   89538.5696
63900.182    0.1884     0.1266     355217      155536.0000   57862.7786  14.260      0.000      16.045           -0.3251     -97.5359   89538.5696
64200.118    0.1615     0.1266     357057      154828.0000   57478.9844  14.120      0.000      15.571           -0.3556    -106.6920   89538.5696
64500.123    0.1673     0.1266     358898      154036.0000   57071.8778  13.980      0.000      15.984           -0.3287     -98.6230   89538.5696
64800.134    0.1638     0.1266     360738      152540.0000   56639.2147  13.840      0.000      15.601           -0.3038     -91.1522   89538.5696
```
