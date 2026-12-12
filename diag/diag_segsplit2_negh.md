# Turing diagnostics: diag_segsplit2_negh

2026-12-12T06:16:51Z on compute-2-03.int.turing.wpi.edu, job 2775420, repo b9d4e03b6b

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
2775308 q_fg_W1_2m_barec_cfl35 long RUNNING 1:01:29 2-00:00:00 compute-3-02 N/A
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
2775309 q_diag_cpufault_mass_cfl35 short PENDING 0:00 30:00 (Dependency) N/A
2775419 flood_queue short PENDING 0:00 20:00 (BeginTime) N/A
2775420 q_diag_segsplit2_negh short RUNNING 0:33 30:00 compute-2-03 N/A
array tasks expanded: 52, job records: 31
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2770204 short     mgeldokl      66154          0       4788      60361          6       1000
        2770205 short     mgeldokl      66154          0       4788      60361          6       1000
        2770206 short     mgeldokl      66154          0       4788      60361          6       1000
        2770207 short     mgeldokl      66154          0       4788      60361          6       1000
        2770208 short     mgeldokl      66154          0       4788      60361          6       1000
        2770209 short     mgeldokl      66154          0       4788      60361          6       1000
        2770210 short     mgeldokl      66154          0       4788      60361          6       1000
        2770211 short     mgeldokl      66154          0       4788      60361          6       1000
        2770212 short     mgeldokl      66154          0       4788      60361          6       1000
        2771879 short     mgeldokl      65554          0       4188      60361          6       1000
        2771880 short     mgeldokl      65554          0       4188      60361          6       1000
        2771881 short     mgeldokl      65554          0       4188      60361          6       1000
        2771882 short     mgeldokl      65554          0       4188      60361          6       1000
        2774299 short     mgeldokl      64351          0       2985      60361          6       1000
        2774300 short     mgeldokl      64351          0       2985      60361          6       1000
        2774301 short     mgeldokl      64351          0       2985      60361          6       1000
        2774302 short     mgeldokl      64351          0       2985      60361          6       1000
        2774303 short     mgeldokl      64351          0       2985      60361          6       1000
        2774304 short     mgeldokl      64351          0       2985      60361          6       1000
        2774305 short     mgeldokl      64351          0       2985      60361          6       1000
        2774306 short     mgeldokl      64351          0       2985      60361          6       1000
        2774307 short     mgeldokl      64351          0       2985      60361          6       1000
        2774926 short     mgeldokl      62550          0       1184      60361          6       1000
        2774927 short     mgeldokl      62550          0       1184      60361          6       1000
        2774928 short     mgeldokl      62550          0       1184      60361          6       1000
        2774929 short     mgeldokl      62550          0       1184      60361          6       1000
        2774930 short     mgeldokl      62550          0       1184      60361          6       1000
        2774931 short     mgeldokl      62550          0       1184      60361          6       1000
        2774932 short     mgeldokl      62550          0       1184      60361          6       1000
        2774933 short     mgeldokl      62550          0       1184      60361          6       1000
        2774934 short     mgeldokl      62550          0       1184      60361          6       1000
        2775309 short     mgeldokl      61647          0        281      60361          5       1000
        2775419 short     mgeldokl      61366          0          0      60361          5       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G down*
      3 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G allocated
      1 gpu-4-14 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G down*
      7 aswin-02 EPYC-7543 (null) reserved
      3 compute-2-01 EPYC-7543,AMD (null) allocated
      5 compute-2-02 EPYC-7543,AMD (null) mixed
      2 compute-3-05 EPYC-9654,AMD (null) allocated
      6 compute-3-01 EPYC-9654,AMD (null) mixed
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G mixed-
      2 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G mixed-
      3 compute-4-01 Intel,6767P (null) allocated
      4 compute-4-02 Intel,6767P (null) mixed
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G reserved
      3 gpu-5-23 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G allocated
      1 gpu-5-24 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G drained
      1 gpu-5-43 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed
      7 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed-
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
2684774 vajagadeesh 116346 N/A DependencyNeverSatisfied
2691966 vajagadeesh 109779 N/A DependencyNeverSatisfied
2692331 vajagadeesh 109538 N/A DependencyNeverSatisfied
2694798 vajagadeesh 107870 N/A DependencyNeverSatisfied
2426714 aakarande 107227 N/A DependencyNeverSatisfied
2426715 aakarande 107225 N/A Dependency
2426647 aakarande 107225 N/A DependencyNeverSatisfied
2618167_7 rvwani 85515 gres/gpu:4 Priority
2618167_1 rvwani 85513 gres/gpu:4 Priority
2716979_[0-5] pgundu 85370 gres/gpu:H200:1 Priority
2618870 oiguest 81977 gres/gpu:1 Dependency
2618869 oiguest 81977 gres/gpu:1 Dependency
2618868 oiguest 81977 gres/gpu:1 Dependency
2618867 oiguest 81977 gres/gpu:1 Dependency
2618866 oiguest 81977 gres/gpu:1 DependencyNeverSatisfied
2768830 mttimko 79090 N/A Dependency
2768829 mttimko 79090 N/A DependencyNeverSatisfied
2768827 mttimko 79090 N/A Dependency
2768826 mttimko 79090 N/A DependencyNeverSatisfied
2768825_[1-54%28] mttimko 79088 N/A DependencyNeverSatisfied
2768835 mttimko 79087 N/A DependencyNeverSatisfied
2768833 mttimko 79087 N/A DependencyNeverSatisfied
2768831 mttimko 79087 N/A DependencyNeverSatisfied
2768828 mttimko 79087 N/A DependencyNeverSatisfied
2725681_[0-19] adfield 78276 gres/gpu:A100:1 DependencyNeverSatisfied
2725682 adfield 78276 N/A DependencyNeverSatisfied
2670686_0 rvwani 69980 gres/gpu:4 Priority
2775246 jchang2 69213 gres/gpu:1,gres/gpumem:80G Dependency
2775245 jchang2 69213 gres/gpu:1,gres/gpumem:80G Dependency
2725335 ajamali 67624 gres/gpu:H200:1 Priority
2726176 ajamali 67008 gres/gpu:H200:1 Priority
2726959 ajamali 66679 gres/gpu:H200:1 Priority
2727233 ajamali 66528 gres/gpu:H200:1 Priority
2770204_[0-7] mgeldokla 66154 gres/gpu:1 Priority
2770205_7 mgeldokla 66154 N/A Dependency
2770205_6 mgeldokla 66154 N/A Dependency
2770205_5 mgeldokla 66154 N/A Dependency
2770205_4 mgeldokla 66154 N/A Dependency
2770205_3 mgeldokla 66154 N/A Dependency
2770205_2 mgeldokla 66154 N/A Dependency
2770205_1 mgeldokla 66154 N/A Dependency
2770205_0 mgeldokla 66154 N/A Dependency
2774299_[0-7] mgeldokla 64351 gres/gpu:1 Priority
2774300_7 mgeldokla 64351 N/A Dependency
2774300_6 mgeldokla 64351 N/A Dependency
2774300_5 mgeldokla 64351 N/A Dependency
2774300_4 mgeldokla 64351 N/A Dependency
2774300_3 mgeldokla 64351 N/A Dependency
2774300_2 mgeldokla 64351 N/A Dependency
2774300_1 mgeldokla 64351 N/A Dependency
2774300_0 mgeldokla 64351 N/A Dependency
2774531 yzhao19 63414 gres/gpu:H200:1 Priority
2774530 yzhao19 63414 gres/gpu:H200:1 Priority
2774532 yzhao19 63413 N/A Dependency
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2768836 mttimko 88086 N/A Dependency
2755315 egsmith 64310 gres/gpu:V100:1 Nodes required for job are DOWN, DRAINED or reserved for jobs in higher priority partitions
2734654 qli7 29208 gres/gpu:H200:1 Priority
2773181 dsingh1 17734 gres/gpu:1,gres/gpumem:8G QOSMaxGRESPerUser
2774556 kle6 17681 gres/gpu:1 Dependency
2774476 dsingh1 16723 gres/gpu:1,gres/gpumem:40G Dependency
2774953 kle6 16426 N/A Dependency
2751495 dsingh1 5195 N/A Dependency
2751494_[10-11] dsingh1 1 gres/gpu:1,gres/gpumem:24G QOSMaxGRESPerUser
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
     33 N/A compute-3-06
     17 N/A compute-3-08
     16 N/A compute-4-06
     14 N/A compute-3-01
     13 N/A compute-4-05
     12 N/A gpu-5-44
     12 N/A gpu-5-28
     11 N/A compute-4-08
     11 N/A compute-3-07
      9 N/A compute-4-02
      9 N/A compute-3-04
      9 N/A compute-2-06
      8 N/A gpu-5-23
      8 N/A compute-2-03
      7 N/A compute-2-08
      6 N/A gpu-5-42
      6 N/A compute-2-05
      6 N/A compute-2-04
      5 N/A compute-2-07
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
compute-2-02 (null) 51/13/0/64 mixed
compute-2-03 (null) 59/5/0/64 mixed
compute-2-04 (null) 64/0/0/64 allocated
compute-2-05 (null) 64/0/0/64 allocated
compute-2-06 (null) 63/1/0/64 mixed
compute-2-07 (null) 56/8/0/64 mixed
compute-2-08 (null) 47/17/0/64 mixed
compute-3-01 (null) 117/75/0/192 mixed
compute-3-02 (null) 144/48/0/192 mixed
compute-3-03 (null) 162/30/0/192 mixed
compute-3-04 (null) 184/8/0/192 mixed
compute-3-05 (null) 192/0/0/192 allocated
compute-3-06 (null) 191/1/0/192 mixed
compute-3-07 (null) 192/0/0/192 allocated
compute-3-08 (null) 126/66/0/192 mixed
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
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96/0/0/96 allocated
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 drained
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 58/38/0/96 mixed-
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 60/36/0/96 mixed-
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 34/62/0/96 mixed-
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
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 24/72/0/96 mixed-
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 24/72/0/96 mixed-
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 88/8/0/96 mixed-
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 24/72/0/96 mixed-
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed-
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

## sacct 2775307,2775310

```
$ sacct -P -j 2775307,2775310 --format=JobID,JobName%30,Partition,State,ExitCode,Submit,Start,End,Elapsed,MaxRSS,ReqMem,AllocTRES%60,NodeList
JobID|JobName|Partition|State|ExitCode|Submit|Start|End|Elapsed|MaxRSS|ReqMem|AllocTRES|NodeList
2775307|q_segsplit2_dev_aug2021|short|COMPLETED|0:0|2026-12-12T05:15:40|2026-12-12T05:15:51|2026-12-12T05:26:42|00:10:51||160G|billing=1,cpu=1,mem=160G,node=1|compute-2-07
2775307.batch|batch||COMPLETED|0:0|2026-12-12T05:15:51|2026-12-12T05:15:51|2026-12-12T05:26:42|00:10:51|7008616K||cpu=1,mem=160G,node=1|compute-2-07
2775310|q_negh_build|short|OUT_OF_MEMORY|0:125|2026-12-12T05:15:40|2026-12-12T05:15:51|2026-12-12T05:17:41|00:01:50||16G|billing=8,cpu=8,mem=16G,node=1|compute-2-03
2775310.batch|batch||OUT_OF_MEMORY|0:125|2026-12-12T05:15:51|2026-12-12T05:15:51|2026-12-12T05:17:41|00:01:50|16774284K||cpu=8,mem=16G,node=1|compute-2-03
```

## tail finegrid_2775307.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/finegrid_2775307.out
-rw-rw-r-- 1 mgeldokla mgeldokla 1015 Dec 12 05:26 /home/mgeldokla/mass-flood-watch/finegrid_2775307.out
$ tail -n 120 /home/mgeldokla/mass-flood-watch/finegrid_2775307.out
ERROR: Unable to locate a modulefile for '{miniconda3/25.1.1/24g7bpu <L>}'
ERROR: Unable to locate a modulefile for '{cuda/12.9.0/b3yzg3f <L>}'
ERROR: Unable to locate a modulefile for '{cuda/12.9.0/b3yzg3f <L>}'
 "prototype_runtime_s": 602.0
}
wrote /home/mgeldokla/scratch/segsplit2/rc_aug2021_x1_cn88_i20_n
Traceback (most recent call last):
  File "/home/mgeldokla/mass-flood-watch/proto/segsplit_v2_dev.py", line 157, in <module>
    main()
  File "/home/mgeldokla/mass-flood-watch/proto/segsplit_v2_dev.py", line 65, in main
    hm = np.load(os.path.join(a.orig, 'hmax_cm.npz'))['hmax_cm'].astype(float)
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/mgeldokla/envs/roadflood/lib/python3.11/site-packages/numpy/lib/_npyio_impl.py", line 454, in load
    fid = stack.enter_context(open(os.fspath(file), "rb"))
                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'results/rc_aug2021_x1_cn88_i20_n/hmax_cm.npz'
nothing to commit
```

## tail build_negh_2775310.log

```
$ ls -la /home/mgeldokla/mass-flood-watch/build_negh_2775310.log
-rw-rw-r-- 1 mgeldokla mgeldokla 5352 Dec 12 05:17 /home/mgeldokla/mass-flood-watch/build_negh_2775310.log
$ tail -n 120 /home/mgeldokla/mass-flood-watch/build_negh_2775310.log
ERROR: Unable to locate a modulefile for '{miniconda3/25.1.1/24g7bpu <L>}'
ERROR: Unable to locate a modulefile for '{cuda/12.9.0/b3yzg3f <L>}'
ERROR: Unable to locate a modulefile for '{cuda/12.9.0/b3yzg3f <L>}'
05:16:04 patched iterateq.cpp: negative-depth reset counter (mfw-neghcount)
05:16:04 $ apt-get -qq update && DEBIAN_FRONTEND=noninteractive apt-get -qq install -y cmake libnetcdf-dev netcdf-bin libnuma-dev > /dev/null
05:16:04 E: Could not open lock file /var/lib/apt/lists/lock - open (13: Permission denied)
E: Unable to lock directory /var/lib/apt/lists/
W: Problem unlinking the file /var/cache/apt/pkgcache.bin - RemoveCaches (13: Permission denied)
W: Problem unlinking the file /var/cache/apt/srcpkgcache.bin - RemoveCaches (13: Permission denied)

05:16:04 cmake files: ['config.default.cmake', 'config.cmake', 'CMakeLists.txt']
05:16:04 build switches found: ['CMAKE_CUDA_ARCHITECTURES', 'CMAKE_CUDA_COMPILER', '_NETCDF']
05:16:04 config.cmake used:
set(_NETCDF ON)
add_compile_definitions(_NUMERIC_MODE=1)
add_compile_definitions(_ONLY_RECT=1)
add_compile_definitions(_PROFILE_MODE=0)
add_compile_definitions(_DISABLE_WET_DRY=0)
add_compile_definitions(_CALCULATE_Q_MODE=1)
add_compile_definitions(_SGM_BY_BLOCKS=0)
add_compile_definitions(_BALANCE_TYPE=0)

05:16:04 $ cmake -S /home/mgeldokla/scratch/lisflood_negh/src/LISFLOOD-FP -B /home/mgeldokla/scratch/lisflood_negh/build_cpu -DCMAKE_BUILD_TYPE=Release -D_NETCDF=ON
05:16:14 $ cmake --build /home/mgeldokla/scratch/lisflood_negh/build_cpu -j 64
05:17:41 name, ".mass");
      |                   ^~~~~~
In function ‘int sprintf(char*, const char*, ...)’,
    inlined from ‘void lis::cuda::acc_nugrid::Simulation::run(Fnames&, States&, Pars&, Solver&, int)’ at /home/mgeldokla/scratch/lisflood_negh/src/LISFLOOD-FP/cuda/acc_nugrid/cuda_acc_nugrid_simulate.cu:345:8:
/usr/include/x86_64-linux-gnu/bits/stdio2.h:30:31: note: ‘__builtin___sprintf_chk’ output between 6 and 517 bytes into a destination of size 255
   30 |   return __builtin___sprintf_chk (__s, __USE_FORTIFY_LEVEL - 1,
      |        ~~~~~~~~~~~~~~~~~~~~~~~^~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~                                                  
/home/mgeldokla/scratch/lisflood_negh/src/LISFLOOD-FP/cuda/acc_nugrid/cuda_acc_nugrid_simulate.cu: In member function ‘void lis::cuda::acc_nugrid::Simulation::run(Fnames&, States&, Pars&, Solver&, int)’:
/home/mgeldokla/scratch/lisflood_negh/src/LISFLOOD-FP/cuda/acc_nugrid/cuda_acc_nugrid_simulate.cu:400:19: warning: ‘%s’ directive writing up to 511 bytes into a region of size 255 [-Wformat-overflow=]
  400 |         sprintf(fullpath, "%s%s", filenames.resrootname, ".stage");
      |                   ^~~~~~
In function ‘int sprintf(char*, const char*, ...)’,
    inlined from ‘void lis::cuda::acc_nugrid::Simulation::run(Fnames&, States&, Pars&, Solver&, int)’ at /home/mgeldokla/scratch/lisflood_negh/src/LISFLOOD-FP/cuda/acc_nugrid/cuda_acc_nugrid_simulate.cu:400:8:
/usr/include/x86_64-linux-gnu/bits/stdio2.h:30:31: note: ‘__builtin___sprintf_chk’ output between 7 and 518 bytes into a destination of size 255
   30 |   return __builtin___sprintf_chk (__s, __USE_FORTIFY_LEVEL - 1,
      |        ~~~~~~~~~~~~~~~~~~~~~~~^~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~                                                  
/home/mgeldokla/scratch/lisflood_negh/src/LISFLOOD-FP/cuda/acc_nugrid/cuda_acc_nugrid_simulate.cu: In member function ‘void lis::cuda::acc_nugrid::Simulation::run(Fnames&, States&, Pars&, Solver&, int)’:
/home/mgeldokla/scratch/lisflood_negh/src/LISFLOOD-FP/cuda/acc_nugrid/cuda_acc_nugrid_simulate.cu:429:19: warning: ‘%s’ directive writing up to 511 bytes into a region of size 255 [-Wformat-overflow=]
  429 |         sprintf(fullpath, "%s%s", filenames.resrootname, ".velocity");
      |                   ^~~~~~
In function ‘int sprintf(char*, const char*, ...)’,
    inlined from ‘void lis::cuda::acc_nugrid::Simulation::run(Fnames&, States&, Pars&, Solver&, int)’ at /home/mgeldokla/scratch/lisflood_negh/src/LISFLOOD-FP/cuda/acc_nugrid/cuda_acc_nugrid_simulate.cu:429:8:
/usr/include/x86_64-linux-gnu/bits/stdio2.h:30:31: note: ‘__builtin___sprintf_chk’ output between 10 and 521 bytes into a destination of size 255
   30 |   return __builtin___sprintf_chk (__s, __USE_FORTIFY_LEVEL - 1,
      |        ~~~~~~~~~~~~~~~~~~~~~~~^~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~                                                  
gmake[1]: *** [CMakeFiles/Makefile2:275: CMakeFiles/lisflood.dir/all] Error 2
gmake: *** [Makefile:91: all] Error 2

Traceback (most recent call last):
  File "<stdin>", line 5, in <module>
  File "/home/mgeldokla/mass-flood-watch/sim/colab/w9_lisflood.py", line 782, in build_lisflood
    return attempt(False)
           ^^^^^^^^^^^^^^
  File "/home/mgeldokla/mass-flood-watch/sim/colab/w9_lisflood.py", line 772, in attempt
    sh(f'cmake --build {bld} -j {os.cpu_count() or 2}', timeout=3600)
  File "/home/mgeldokla/mass-flood-watch/sim/colab/w9_lisflood.py", line 461, in sh
    if check: raise RuntimeError(f'command failed ({p.returncode})')
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
RuntimeError: command failed (2)
[2026-12-12T05:17:41.898] error: Detected 3 oom_kill events in StepId=2775310.batch. Some of the step tasks have been OOM Killed.
```
