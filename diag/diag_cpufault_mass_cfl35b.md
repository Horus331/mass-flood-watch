# Turing diagnostics: diag_cpufault_mass_cfl35b

2026-12-12T16:08:44Z on compute-2-08.int.turing.wpi.edu, job 2775516, repo d0c9049ff5

## disk and quota

```
$ df -h /home/mgeldokla /home/mgeldokla/scratch /home/mgeldokla/scratch/lisflood
Filesystem                                                                                                                                                        Size  Used Avail Use% Mounted on
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/home/1c0b431a-0173-438f-85b5-1dfe3ac805cc     1.8P  1.2P  608T  67% /home
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  608T  67% /scratch
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  608T  67% /scratch
$ readlink -f /home/mgeldokla/scratch
/scratch/mgeldokla
$ quota -s
timeout: failed to run command 'quota': Permission denied
$ bash -c du -sh /home/mgeldokla/scratch/lisflood/* 2>/dev/null | sort -h | tail -n 50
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
39G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121212_m1
39G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121212_m2
39G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121212_m3
39G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_fg_L2_0p5m
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121012_m0
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121012_m1
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121012_m2
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121012_m3
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121012_m4
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121012_m5
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121012_m6
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121012_m7
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121212_m0
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121212_m4
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121212_m5
41G	/home/mgeldokla/scratch/lisflood/inlets_v1
41G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120600_m0
41G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121212_m6
41G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121212_m7
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_any
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_t2
195G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_probe_d3_10m_sep2023
$ du -sh /home/mgeldokla/scratch/lisflood
8.7T	/home/mgeldokla/scratch/lisflood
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
short* up 1-00:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
short* up 1-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
short* up 1-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
short* up 1-00:00:00 30 (null) 64+ 512000+
short* up 1-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
short* up 1-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
short* up 1-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
long up 7-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
long up 7-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
long up 7-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
long up 7-00:00:00 30 (null) 64+ 512000+
long up 7-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
long up 7-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
long up 7-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
quick up 12:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
quick up 12:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
quick up 12:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
quick up 12:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
quick up 12:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
quick up 12:00:00 30 (null) 64+ 512000+
quick up 12:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
quick up 12:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
quick up 12:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
research up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
research up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
research up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
research up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
research up infinite 24 (null) 64+ 512000+
research up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
research up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
scavenger up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
scavenger up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
scavenger up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
scavenger up infinite 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
scavenger up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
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
2776578 flood_queue short PENDING 0:00 20:00 (BeginTime) N/A
2775516 q_diag_cpufault_mass_cfl35b short RUNNING 0:21 30:00 compute-2-08 N/A
2776326_7 q_fcd3_forecast_d3_2026121212_post short RUNNING 18:25 8:00:00 compute-4-06 N/A
2776326_6 q_fcd3_forecast_d3_2026121212_post short RUNNING 26:27 8:00:00 compute-4-05 N/A
2776326_5 q_fcd3_forecast_d3_2026121212_post short RUNNING 51:32 8:00:00 compute-3-03 N/A
2776326_4 q_fcd3_forecast_d3_2026121212_post short RUNNING 54:33 8:00:00 compute-3-01 N/A
2776326_3 q_fcd3_forecast_d3_2026121212_post short RUNNING 1:03:35 8:00:00 compute-4-08 N/A
2776326_2 q_fcd3_forecast_d3_2026121212_post short RUNNING 1:30:10 8:00:00 compute-2-01 N/A
2776326_1 q_fcd3_forecast_d3_2026121212_post short RUNNING 1:31:41 8:00:00 compute-2-03 N/A
2776326_0 q_fcd3_forecast_d3_2026121212_post short RUNNING 1:41:43 8:00:00 compute-2-02 N/A
array tasks expanded: 10, job records: 10
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2776578 short     mgeldokl      61091          0         86      60000          5       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G down*
      2 gpu-4-12 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G allocated
      1 gpu-4-14 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G down*
      1 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G mixed-
      7 aswin-02 EPYC-7543 (null) reserved
      1 compute-2-07 EPYC-7543,AMD (null) allocated
      7 compute-2-01 EPYC-7543,AMD (null) mixed
      2 compute-3-02 EPYC-9654,AMD (null) allocated
      6 compute-3-01 EPYC-9654,AMD (null) mixed
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G mixed-
      2 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G mixed-
      3 compute-4-01 Intel,6767P (null) allocated
      4 compute-4-02 Intel,6767P (null) mixed
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G reserved
      1 gpu-5-24 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G drained
     11 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed
      1 gpu-6-17 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G drained
      2 gpu-6-19 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G idle
     17 gpu-6-01 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed
      1 gpu-3-01 V100 gpu:V100:10(S:0-1),gpumem:no_consume:32G drained
      1 $ sinfo -N -p short -o %N %f %G %T --noheader
$ squeue -p short -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2413510 ttjokro 173736 N/A DependencyNeverSatisfied
2589697 zhuang5 157980 N/A Dependency
2210407 zhuang5 157980 N/A DependencyNeverSatisfied
2210346 zhuang5 157980 N/A DependencyNeverSatisfied
2422034 bluitel 145429 N/A DependencyNeverSatisfied
2684774 vajagadeesh 119297 N/A DependencyNeverSatisfied
2691966 vajagadeesh 112730 N/A DependencyNeverSatisfied
2692331 vajagadeesh 112490 N/A DependencyNeverSatisfied
2694798 vajagadeesh 110821 N/A DependencyNeverSatisfied
2426714 aakarande 107227 N/A DependencyNeverSatisfied
2426715 aakarande 107225 N/A Dependency
2426647 aakarande 107225 N/A DependencyNeverSatisfied
2618870 oiguest 84929 gres/gpu:1 Dependency
2618869 oiguest 84929 gres/gpu:1 Dependency
2618868 oiguest 84929 gres/gpu:1 Dependency
2618867 oiguest 84929 gres/gpu:1 Dependency
2618866 oiguest 84929 gres/gpu:1 DependencyNeverSatisfied
2768830 mttimko 82041 N/A Dependency
2768829 mttimko 82041 N/A DependencyNeverSatisfied
2768827 mttimko 82041 N/A Dependency
2768826 mttimko 82041 N/A DependencyNeverSatisfied
2768825_[1-54%28] mttimko 82040 N/A DependencyNeverSatisfied
2768835 mttimko 82038 N/A DependencyNeverSatisfied
2768833 mttimko 82038 N/A DependencyNeverSatisfied
2768831 mttimko 82038 N/A DependencyNeverSatisfied
2768828 mttimko 82038 N/A DependencyNeverSatisfied
2725681_[0-19] adfield 81228 gres/gpu:A100:1 DependencyNeverSatisfied
2725682 adfield 81228 N/A DependencyNeverSatisfied
2670686_0 rvwani 72931 gres/gpu:4 Resources
2726176 ajamali 69959 gres/gpu:H200:1 Priority
2726959 ajamali 69630 gres/gpu:H200:1 Priority
2727233 ajamali 69479 gres/gpu:H200:1 Priority
2774531 yzhao19 66365 gres/gpu:H200:1 Priority
2774530 yzhao19 66365 gres/gpu:H200:1 Priority
2774532 yzhao19 66365 N/A Dependency
2735815_5 egsmith 65195 gres/gpu:1 Dependency
2735815_4 egsmith 65195 gres/gpu:1 Dependency
2735815_3 egsmith 65195 gres/gpu:1 Dependency
2735815_2 egsmith 65195 gres/gpu:1 Dependency
2735815_1 egsmith 65195 gres/gpu:1 Dependency
2735815_0 egsmith 65195 gres/gpu:1 Dependency
2735814_[0-5%2] egsmith 65195 gres/gpu:1 Dependency
2735813_[0-5%6] egsmith 65195 gres/gpu:1 Dependency
2735812_[0-5%6] egsmith 65195 gres/gpu:1 Dependency
2775209_[19-23%12] cpinciroli 62446 N/A JobArrayTaskLimit
2776578 mgeldokla 61091 N/A BeginTime
2776148_[1] ypei 59949 N/A Dependency
2670686_5 rvwani 58983 gres/gpu:4 Resources
2752567 rsaadatifard 57635 gres/gpu:4 QOSMaxGRESPerUser
2752568 rsaadatifard 57635 gres/gpu:4 QOSMaxGRESPerUser
2752569 rsaadatifard 57635 gres/gpu:4 QOSMaxGRESPerUser
2752570 rsaadatifard 57635 gres/gpu:4 QOSMaxGRESPerUser
2596010_11 rvwani 57202 gres/gpu:4 Priority
2768392 ajamali 52136 gres/gpu:H200:1 Priority
2768393 ajamali 52136 gres/gpu:H200:1 Priority
2769206 ajamali 51865 gres/gpu:H200:1 Priority
2774268_[0-5%6] egsmith 51248 gres/gpu:1 Dependency
2774269_[0-5%6] egsmith 51247 gres/gpu:1 Dependency
2774648 egsmith 50385 gres/gpu:1 Dependency
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2768836 mttimko 91038 N/A Dependency
2755315 egsmith 67262 gres/gpu:V100:1 Nodes required for job are DOWN, DRAINED or reserved for jobs in higher priority partitions
2734654 qli7 32159 gres/gpu:H200:1 Priority
2774556 kle6 20632 gres/gpu:1 Dependency
2774953 kle6 19377 N/A Dependency
2775563 dsingh1 16439 gres/gpu:1,gres/gpumem:44G Dependency
2776589 dsingh1 13981 gres/gpu:1,gres/gpumem:24G QOSMaxGRESPerUser
2776548 qli7 11708 gres/gpu:H200:1 Priority
2776547 qli7 11707 gres/gpu:H200:1 Priority
2776546 qli7 11706 gres/gpu:H200:1 Priority
2751495 dsingh1 8146 N/A Dependency
2751494_[10-11] dsingh1 1 gres/gpu:1,gres/gpumem:24G QOSMaxGRESPerUser
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
     23 N/A compute-3-01
     21 N/A compute-3-02
     12 N/A compute-4-02
     12 N/A compute-2-08
     11 N/A compute-4-08
     11 N/A compute-4-06
     10 N/A gpu-5-44
     10 N/A compute-4-05
     10 N/A compute-2-06
     10 N/A compute-2-01
      8 N/A compute-2-04
      8 N/A compute-2-02
      7 N/A compute-2-07
      7 N/A compute-2-05
      7 N/A compute-2-03
      6 N/A gpu-5-23
      6 N/A compute-3-04
      5 N/A compute-3-07
      5 N/A compute-3-03
      4 gres/gpu:H200:1 gpu-5-31
      4 N/A gpu-5-26
      4 N/A compute-4-01
      4 N/A compute-3-08
      3 gres/gpu:H200:1 gpu-5-32
      3 gres/gpu:1 gpu-5-41
      3 gres/gpu:1 gpu-5-28
      3 gres/gpu:1 gpu-5-22
      3 gres/gpu:1 gpu-5-21
      3 N/A gpu-5-28
      2 gres/gpu:A100:1 gpu-4-15
$ sinfo -p short -N -o %N %G %C %T --noheader
aswin-02 (null) 0/64/0/64 reserved
aswin-03 (null) 0/64/0/64 reserved
aswin-04 (null) 0/64/0/64 reserved
aswin-05 (null) 0/64/0/64 reserved
aswin-06 (null) 0/64/0/64 reserved
aswin-07 (null) 0/64/0/64 reserved
aswin-08 (null) 0/64/0/64 reserved
compute-2-01 (null) 60/4/0/64 mixed
compute-2-02 (null) 58/6/0/64 mixed
compute-2-03 (null) 50/14/0/64 mixed
compute-2-04 (null) 60/4/0/64 mixed
compute-2-05 (null) 52/12/0/64 mixed
compute-2-06 (null) 50/14/0/64 mixed
compute-2-07 (null) 64/0/0/64 allocated
compute-2-08 (null) 59/5/0/64 mixed
compute-3-01 (null) 190/2/0/192 mixed
compute-3-02 (null) 192/0/0/192 allocated
compute-3-03 (null) 186/6/0/192 mixed
compute-3-04 (null) 176/16/0/192 mixed
compute-3-05 (null) 192/0/0/192 allocated
compute-3-06 (null) 67/125/0/192 mixed
compute-3-07 (null) 172/20/0/192 mixed
compute-3-08 (null) 166/26/0/192 mixed
compute-4-01 (null) 128/0/0/128 allocated
compute-4-02 (null) 116/12/0/128 mixed
compute-4-03 (null) 128/0/0/128 allocated
compute-4-05 (null) 100/28/0/128 mixed
compute-4-06 (null) 115/13/0/128 mixed
compute-4-07 (null) 128/0/0/128 allocated
compute-4-08 (null) 122/6/0/128 mixed
gpu-3-01 gpu:V100:10(S:0-1),gpumem:no_consume:32G 0/0/80/80 drained
gpu-4-11 gpu:A100:4,gpumem:no_consume:80G 57/7/0/64 mixed-
gpu-4-12 gpu:A100:4,gpumem:no_consume:80G 64/0/0/64 allocated
gpu-4-14 gpu:A100:4,gpumem:no_consume:80G 0/0/64/64 down*
gpu-4-15 gpu:A100:4,gpumem:no_consume:80G 64/0/0/64 allocated
gpu-5-11 gpu:H100:4(S:0-1),gpumem:no_consume:80G 16/112/0/128 mixed-
gpu-5-21 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 36/60/0/96 mixed
gpu-5-22 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 48/48/0/96 mixed
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 56/40/0/96 mixed
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 drained
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 66/30/0/96 mixed
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 76/20/0/96 mixed
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 50/46/0/96 mixed
gpu-5-28 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 54/42/0/96 mixed
gpu-5-31 gpu:H200:8(S:0-1),gpumem:no_consume:141G 36/92/0/128 mixed-
gpu-5-32 gpu:H200:8(S:0-1),gpumem:no_consume:141G 32/96/0/128 mixed-
gpu-5-41 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 26/70/0/96 mixed
gpu-5-42 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 68/28/0/96 mixed
gpu-5-43 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 24/72/0/96 mixed
gpu-5-44 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 86/10/0/96 mixed
gpu-6-01 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed
gpu-6-02 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 68/28/0/96 mixed
gpu-6-03 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-04 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed
gpu-6-05 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-06 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed
gpu-6-07 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 32/64/0/96 mixed
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 32/64/0/96 mixed
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 4/92/0/96 mixed
gpu-6-14 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed
gpu-6-15 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 drained
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/96/0/96 idle
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/96/0/96 idle
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 0/96/0/96 reserved
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 0/0/112/112 down*
```

## tail $LF_WORK/run_aug2023b_proto_fg_M1_2m_bi_cfl35/results/res.mass

```
$ tail -n 120 /home/mgeldokla/scratch/lisflood/run_aug2023b_proto_fg_M1_2m_bi_cfl35/results/res.mass
29100.050    0.5580     0.3398     41412       127568.0000    7466.8075  0.057       0.000      0.209            -0.0001      -0.0352    4302.2643
29400.348    0.5008     0.3398     41980       255108.0000    9860.6346  0.093       0.000      0.327            -0.0001      -0.0347    6754.4314
29700.399    0.4517     0.3398     42612       304688.0000   12227.0667  0.130       0.000      0.448            -0.0001      -0.0344    9202.7222
30000.367    0.4138     0.3398     43307       342360.0000   14559.4387  0.167       0.000      0.606            -0.0001      -0.0212   11648.4157
30300.255    0.3844     0.3398     44060       378484.0000   16846.9536  0.203       0.000      0.814            -0.0000      -0.0045   14090.7281
30600.291    0.3624     0.3398     44865       415300.0000   19073.3181  0.240       0.000      1.060            -0.0000      -0.0043   16529.2866
30900.025    0.3479     0.3398     45711       452992.0000   21239.8432  0.370       0.000      1.295            -0.0000      -0.0070   18957.1506
31200.066    0.3389     0.3389     46585       489816.0000   23369.1315  0.500       0.000      1.476            -0.0000      -0.0045   21371.3098
31500.236    0.3348     0.3348     47477       521868.0000   25468.1389  0.630       0.000      1.590            -0.0000      -0.0034   23759.9928
31800.269    0.3329     0.3329     48376       548504.0000   27529.7054  0.760       0.000      1.700            -0.0000      -0.0028   26105.3206
32100.242    0.3316     0.3316     49279       571420.0000   29560.3824  0.890       0.000      1.782            -0.0000      -0.0033   28409.0453
32400.158    0.3305     0.3305     50185       589900.0000   31561.3887  1.020       0.000      1.850            -0.0000      -0.0085   30668.8223
32700.009    0.3301     0.3301     51091       578912.0000   31111.9821  0.993       0.000      1.719            -0.0000      -0.0025   30449.5672
33000.039    0.3297     0.3290     52002       567836.0000   30680.4155  0.967       0.000      1.647            -0.0000      -0.0019   30227.9362
33300.057    0.3347     0.3290     52906       559040.0000   30263.1037  0.940       0.000      1.596            -0.0000      -0.0016   30010.5747
33600.229    0.3349     0.3290     53802       548652.0000   29857.8763  0.913       0.000      1.535            -0.0000      -0.0018   29797.2926
33900.134    0.3345     0.3290     54698       538276.0000   29466.2973  0.887       0.000      1.483            -0.0000      -0.0016   29588.0954
34200.260    0.3339     0.3290     55596       527580.0000   29084.9292  0.860       0.000      1.428            -0.0000      -0.0016   29380.9474
34500.193    0.3339     0.3290     56495       517996.0000   28707.1606  0.803       0.000      1.388            -0.0000      -0.0024   29175.8758
34800.293    0.3387     0.3290     57388       509648.0000   28324.6312  0.747       0.000      1.355            -0.0000      -0.0030   28972.0768
35100.191    0.3434     0.3290     58266       501664.0000   27935.3297  0.690       0.000      1.330            -0.0000      -0.0032   28769.6467
35400.205    0.3447     0.3290     59138       493724.0000   27539.9664  0.633       0.000      1.315            -0.0000      -0.0022   28572.1246
35700.299    0.3460     0.3290     60007       485700.0000   27138.0552  0.577       0.000      1.314            -0.0000      -0.0023   28383.1066
36000.191    0.3474     0.3290     60872       475608.0000   26727.4370  0.520       0.000      1.321            -0.0000      -0.0015   28203.4554
36300.331    0.3490     0.3290     61734       464744.0000   26315.7974  0.530       0.000      1.322            -0.0000      -0.0022   28031.1868
36600.170    0.3508     0.3290     62591       451860.0000   25915.9412  0.540       0.000      1.311            -0.0000      -0.0025   27865.8376
36900.235    0.3528     0.3290     63444       435376.0000   25531.7556  0.550       0.000      1.291            -0.0000      -0.0019   27708.7621
37200.006    0.3551     0.3290     64291       421544.0000   25164.2186  0.560       0.000      1.265            -0.0000      -0.0027   27558.1946
37500.010    0.3576     0.3290     65133       408848.0000   24812.8118  0.570       0.000      1.236            -0.0000      -0.0018   27412.5146
37800.046    0.3603     0.3290     65969       398188.0000   24477.7518  0.580       0.000      1.204            -0.0000      -0.0012   27270.8783
38100.071    0.3577     0.3290     66805       385648.0000   24160.2905  0.600       0.000      1.171            -0.0000      -0.0015   27132.6208
38400.257    0.3573     0.3290     67645       372024.0000   23861.3394  0.620       0.000      1.138            -0.0000      -0.0012   26997.2071
38700.267    0.3569     0.3290     68485       355808.0000   23580.6210  0.640       0.000      1.107            -0.0000      -0.0014   26864.2465
39000.191    0.3542     0.3290     69328       339544.0000   23317.4231  0.660       0.000      1.076            -0.0000      -0.0014   26733.4461
39300.342    0.3494     0.3290     70181       328444.0000   23071.8493  0.680       0.000      1.047            -0.0000      -0.0016   26605.3525
39600.135    0.3448     0.3290     71045       316856.0000   22852.0895  0.700       0.000      1.019            -0.0000      -0.0013   26488.3798
39900.079    0.3410     0.3290     71920       305228.0000   22649.7417  0.683       0.000      0.993            -0.0000      -0.0015   26380.3134
40200.038    0.3397     0.3290     72802       293452.0000   22455.8365  0.667       0.000      0.970            -0.0000      -0.0014   26278.2881
40500.115    0.3410     0.3290     73684       282492.0000   22267.8918  0.650       0.000      0.949            -0.0000      -0.0013   26180.6398
40800.053    0.3431     0.3290     74561       271700.0000   22084.1315  0.633       0.000      0.932            -0.0000      -0.0014   26086.4502
41100.229    0.3454     0.3290     75433       260044.0000   21902.7655  0.617       0.000      0.917            -0.0000      -0.0011   25994.9236
41400.075    0.3479     0.3290     76298       250112.0000   21722.8581  0.600       0.000      0.905            -0.0000      -0.0015   25905.6139
41700.010    0.3505     0.3290     77157       238088.0000   21542.3732  0.577       0.000      0.892            -0.0000      -0.0012   25817.9795
42000.097    0.3532     0.3290     78010       224768.0000   21359.7904  0.553       0.000      0.880            -0.0000      -0.0013   25731.6358
42300.185    0.3537     0.3290     78858       216024.0000   21174.9378  0.530       0.000      0.867            -0.0000      -0.0012   25646.3999
42600.096    0.3528     0.3290     79707       206436.0000   20987.9357  0.507       0.000      0.855            -0.0000      -0.0014   25562.1628
42900.309    0.3519     0.3290     80559       199740.0000   20798.5802  0.483       0.000      0.841            -0.0000      -0.0011   25478.7047
43200.144    0.3511     0.3290     81412       192756.0000   20607.5797  0.460       0.000      0.826            -0.0000      -0.0011   25396.2490
43500.327    0.3503     0.3290     82268       180156.0000   20415.7830  0.443       0.000      0.811            -0.0000      -0.0016   25314.6585
43800.180    0.3495     0.3290     83125       175708.0000   20224.9320  0.427       0.000      0.795            -0.0000      -0.0012   25234.2219
44100.078    0.3488     0.3290     83984       171232.0000   20034.9521  0.410       0.000      0.779            -0.0000      -0.0011   25154.8594
44400.042    0.3480     0.3290     84845       166528.0000   19846.0721  0.393       0.000      0.762            -0.0000      -0.0015   25076.6400
44700.092    0.3473     0.3290     85708       160424.0000   19658.4614  0.377       0.000      0.745            -0.0000      -0.0011   24999.5910
45000.247    0.3467     0.3290     86573       153540.0000   19472.1706  0.360       0.000      0.727            -0.0000      -0.0012   24923.6725
45300.179    0.3460     0.3290     87439       146828.0000   19289.8892  0.360       0.000      0.709            -0.0000      -0.0014   24848.8506
45600.255    0.3454     0.3290     88307       145952.0000   19113.8735  0.360       0.000      0.691            -0.0000      -0.0015   24774.9663
45900.143    0.3448     0.3290     89176       145208.0000   18944.1851  0.360       0.000      0.674            -0.0000      -0.0010   24701.9597
46200.207    0.3442     0.3290     90047       144632.0000   18780.5267  0.360       0.000      0.655            -0.0000      -0.0013   24629.6541
46500.119    0.3437     0.3290     90919       144176.0000   18622.9667  0.360       0.000      0.638            -0.0000      -0.0015   24558.0473
46800.239    0.3431     0.3290     91793       143668.0000   18471.2020  0.360       0.000      0.620            -0.0000      -0.0013   24487.0020
47100.231    0.3426     0.3290     92668       143340.0000   18361.9308  0.343       0.000      0.611            -0.0000      -0.0019   24457.4568
47400.105    0.3421     0.3290     93544       143204.0000   18252.8945  0.327       0.000      0.594            -0.0000      -0.0012   24428.4307
47700.216    0.3416     0.3290     94422       143220.0000   18144.0120  0.310       0.000      0.577            -0.0000      -0.0014   24399.8297
48000.236    0.3411     0.3290     95301       143360.0000   18035.3979  0.293       0.000      0.562            -0.0000      -0.0015   24371.6303
48300.175    0.3406     0.3290     96181       143364.0000   17927.0645  0.277       0.000      0.546            -0.0000      -0.0013   24343.8221
48600.046    0.3401     0.3290     97062       143316.0000   17818.4423  0.260       0.000      0.531            -0.0000      -0.0017   24316.3926
48900.202    0.3397     0.3290     97945       143236.0000   17710.9509  0.253       0.000      0.518            -0.0000      -0.0015   24289.2906
49200.313    0.3393     0.3290     98829       143028.0000   17605.4287  0.247       0.000      0.507            -0.0000      -0.0015   24262.1908
49500.052    0.3389     0.3290     99713       142848.0000   17501.1974  0.240       0.000      0.495            -0.0000      -0.0013   24234.7523
49800.105    0.3385     0.3290     100599      142416.0000   17397.5544  0.233       0.000      0.484            -0.0000      -0.0014   24206.7428
50100.145    0.3381     0.3290     101486      142168.0000   17294.5724  0.227       0.000      0.472            -0.0000      -0.0014   24178.1960
50400.184    0.3377     0.3290     102374      141848.0000   17192.1080  0.220       0.000      0.464            -0.0000      -0.0012   24149.1624
50700.234    0.3373     0.3290     103263      140940.0000   17050.4699  0.217       0.000      0.450            -0.0000      -0.0011   24078.8577
51000.309    0.3370     0.3290     104153      140168.0000   16911.0840  0.213       0.000      0.438            -0.0000      -0.0010   24008.2990
51300.085    0.3367     0.3290     105043      139444.0000   16774.1359  0.210       0.000      0.427            -0.0000      -0.0010   23937.7019
51600.241    0.3363     0.3290     105935      139012.0000   16639.2319  0.207       0.000      0.417            -0.0000      -0.0015   23866.9160
51900.114    0.3360     0.3290     106827      138452.0000   16506.4728  0.203       0.000      0.407            -0.0000      -0.0011   23796.1796
52200.048    0.3357     0.3290     107720      137844.0000   16375.9734  0.200       0.000      0.396            -0.0000      -0.0009   23725.4711
52500.049    0.3354     0.3290     108614      137200.0000   16248.4491  0.203       0.000      0.387            -0.0000      -0.0011   23654.7474
52800.126    0.3351     0.3290     109509      136676.0000   16124.9233  0.207       0.000      0.376            -0.0000      -0.0011   23584.0539
53100.283    0.3349     0.3290     110405      136220.0000   16005.2978  0.210       0.000      0.368            -0.0000      -0.0010   23513.4005
53400.194    0.3346     0.3290     111301      135716.0000   15889.7484  0.213       0.000      0.357            -0.0000      -0.0009   23442.8648
53700.201    0.3343     0.3290     112198      135296.0000   15777.8513  0.217       0.000      0.349            -0.0000      -0.0010   23372.3626
54000.309    0.3341     0.3290     113096      134796.0000   15669.7438  0.220       0.000      0.339            -0.0000      -0.0012   23301.8769
54300.189    0.3338     0.3290     113994      134360.0000   15564.4710  0.217       0.000      0.331            -0.0000      -0.0010   23231.5203
54600.183    0.3336     0.3290     114893      133920.0000   15460.8106  0.213       0.000      0.322            -0.0000      -0.0010   23161.1872
54900.296    0.3333     0.3290     115793      133292.0000   15358.5598  0.210       0.000      0.314            -0.0000      -0.0010   23090.8757
55200.199    0.3331     0.3290     116693      133016.0000   15257.7897  0.207       0.000      0.306            -0.0000      -0.0008   23020.6728
55500.231    0.3329     0.3290     117594      132604.0000   15158.4006  0.203       0.000      0.299            -0.0000      -0.0010   22950.4724
55800.067    0.3327     0.3290     118495      132228.0000   15060.2955  0.200       0.000      0.291            -0.0000      -0.0009   22880.3484
56100.043    0.3325     0.3290     119397      131812.0000   14962.8505  0.193       0.000      0.284            -0.0000      -0.0010   22810.2255
56400.164    0.3323     0.3290     120300      131264.0000   14865.4183  0.187       0.000      0.278            -0.0000      -0.0008   22740.1134
56700.103    0.3321     0.3290     121203      130836.0000   14768.4097  0.180       0.000      0.271            -0.0000      -0.0007   22670.4526
57000.198    0.3319     0.3290     122107      130472.0000   14673.6409  0.173       0.000      0.265            -0.0000      -0.0011   22603.1211
57300.120    0.3317     0.3290     123011      129972.0000   14581.5793  0.167       0.000      0.259            -0.0000      -0.0007   22538.6755
57600.208    0.3315     0.3290     123916      129512.0000   14492.5351  0.160       0.000      0.253            -0.0000      -0.0014   22477.5698
57900.133    0.3313     0.3290     124821      129080.0000   14406.6850  0.160       0.000      0.249            -0.0000      -0.0009   22418.9832
58200.231    0.3311     0.3290     125727      128752.0000   14324.3270  0.160       0.000      0.244            -0.0000      -0.0011   22362.3203
58500.177    0.3310     0.3290     126633      128308.0000   14245.2365  0.160       0.000      0.239            -0.0000      -0.0011   22307.3944
58800.303    0.3308     0.3290     127540      127920.0000   14169.0315  0.160       0.000      0.233            -0.0000      -0.0011   22253.9148
59100.285    0.3307     0.3290     128447      127492.0000   14095.4553  0.160       0.000      0.229            -0.0000      -0.0010   22201.6646
59400.125    0.3305     0.3290     129354      127140.0000   14024.2627  0.160       0.000      0.224            -0.0000      -0.0008   22150.4585
59700.158    0.3304     0.3290     130262      126812.0000   13954.6253  0.157       0.000      0.220            -0.0000      -0.0012   22100.0379
60000.057    0.3302     0.3290     131170      126388.0000   13885.9692  0.153       0.000      0.216            -0.0000      -0.0010   22050.3927
60300.157    0.3301     0.3290     132079      125948.0000   13818.0660  0.150       0.000      0.213            -0.0000      -0.0010   22001.3541
60600.130    0.3299     0.3290     132988      125596.0000   13750.9544  0.147       0.000      0.209            -0.0000      -0.0009   21952.9886
60900.310    0.3298     0.3290     133898      125212.0000   13684.6427  0.143       0.000      0.205            -0.0000      -0.0012   21905.3652
61200.039    0.3297     0.3290     134807      124992.0000   13619.3430  0.140       0.000      0.202            -0.0000      -0.0011   21858.6855
61500.311    0.3295     0.3290     135718      124712.0000   13554.3523  0.133       0.000      0.199            -0.0000      -0.0008   21812.8649
61800.139    0.3294     0.3290     136628      124404.0000   13489.3893  0.127       0.000      0.196            -0.0000      -0.0012   21768.0912
62100.185    0.3293     0.3290     137539      124140.0000   13424.2837  0.120       0.000      0.193            -0.0000      -0.0010   21724.2746
62400.123    0.3292     0.3290     138450      123780.0000   13358.9818  0.113       0.000      0.190            -0.0000      -0.0009   21681.3612
62700.284    0.3291     0.3290     139362      123524.0000   13293.2898  0.107       0.000      0.187            -0.0000      -0.0011   21639.2285
63000.013    0.3289     0.3289     140273      123316.0000   13227.2927  0.100       0.000      0.184            -0.0000      -0.0010   21597.9186
63300.299    0.3288     0.3288     141186      122944.0000   13161.7395  0.100       0.000      0.182            -0.0000      -0.0010   21557.2902
63600.158    0.3287     0.3287     142098      122572.0000   13097.9074  0.100       0.000      0.180            -0.0000      -0.0010   21517.5541
63900.251    0.3286     0.3286     143011      122312.0000   13035.7422  0.100       0.000      0.177            -0.0000      -0.0010   21478.7323
64200.251    0.3285     0.3285     143924      122044.0000   12975.3080  0.100       0.000      0.174            -0.0000      -0.0008   21440.8958
64500.160    0.3284     0.3284     144837      121772.0000   12916.6102  0.100       0.000      0.172            -0.0000      -0.0007   21404.0665
64800.310    0.3283     0.3283     145751      121492.0000   12859.5295  0.100       0.000      0.169            -0.0000      -0.0009   21368.1636
```

## tail $LF_WORK/run_aug2023b_proto_fg_M1_2m_bi/results/res.mass

```
$ tail -n 120 /home/mgeldokla/scratch/lisflood/run_aug2023b_proto_fg_M1_2m_bi/results/res.mass
29100.565    1.0000     0.5974     29346       128340.0000    7453.3872  0.057       0.000      0.226            -0.0017      -0.5044    4301.9222
29400.564    0.9993     0.5974     29646       256600.0000    9844.2790  0.093       0.000      0.320            -0.0040      -1.1890    6751.4216
29700.016    0.9021     0.5974     29962       307488.0000   12204.8961  0.130       0.000      0.462            -0.0023      -0.6782    9194.5067
30000.020    0.8266     0.5974     30310       345608.0000   14536.5115  0.167       0.000      0.599            -0.0013      -0.3823   11640.3771
30300.034    0.7683     0.5974     30687       382200.0000   16822.9386  0.203       0.000      0.815            -0.0006      -0.1849   14083.4194
30600.249    0.7243     0.5974     31090       419180.0000   19048.9832  0.240       0.000      1.059            -0.0001      -0.0397   16522.9672
30900.565    0.6957     0.5974     31514       456976.0000   21218.3754  0.370       0.000      1.307            -0.0001      -0.0294   18954.9886
31200.538    0.6777     0.5974     31951       493796.0000   23345.5741  0.500       0.000      1.458            -0.0001      -0.0225   21367.7686
31500.013    0.6696     0.5974     32396       524940.0000   25436.4301  0.630       0.000      1.587            -0.0000      -0.0132   23748.4417
31800.374    0.6657     0.5974     32846       550844.0000   27496.2864  0.760       0.000      1.699            -0.0001      -0.0188   26093.5797
32100.012    0.6632     0.5974     33297       573324.0000   29522.0641  0.890       0.000      1.787            -0.0001      -0.0184   28392.7447
32400.587    0.6610     0.5974     33751       591500.0000   31525.8125  1.020       0.000      1.862            -0.0001      -0.0157   30656.3435
32700.459    0.6605     0.5974     34204       580496.0000   31075.2596  0.993       0.000      1.727            -0.0000      -0.0109   30436.4487
33000.253    0.6597     0.5974     34659       569864.0000   30643.3821  0.967       0.000      1.652            -0.0000      -0.0094   30214.7413
33300.368    0.6695     0.5974     35111       560576.0000   30224.6360  0.940       0.000      1.600            -0.0000      -0.0087   29997.0007
33600.507    0.6697     0.5974     35559       550064.0000   29817.4748  0.913       0.000      1.545            -0.0000      -0.0083   29783.5032
33900.383    0.6690     0.5974     36007       539724.0000   29423.5981  0.887       0.000      1.486            -0.0000      -0.0091   29574.0477
34200.487    0.6677     0.5974     36456       529060.0000   29039.9732  0.860       0.000      1.434            -0.0000      -0.0082   29366.5578
34500.072    0.6677     0.5974     36905       519516.0000   28660.3772  0.803       0.000      1.394            -0.0000      -0.0093   29161.4426
34800.494    0.6774     0.5974     37352       511160.0000   28275.4152  0.747       0.000      1.360            -0.0000      -0.0119   28957.1228
35100.375    0.6868     0.5974     37791       502984.0000   27884.2070  0.690       0.000      1.334            -0.0000      -0.0116   28754.4784
35400.371    0.6893     0.5974     38227       495072.0000   27486.3709  0.633       0.000      1.322            -0.0000      -0.0116   28556.3548
35700.098    0.6919     0.5974     38661       487124.0000   27081.8476  0.577       0.000      1.326            -0.0000      -0.0092   28366.9380
36000.313    0.6948     0.5974     39094       477056.0000   26667.2289  0.520       0.000      1.331            -0.0000      -0.0121   28186.3644
36300.426    0.6979     0.5974     39525       466396.0000   26252.6016  0.530       0.000      1.329            -0.0000      -0.0104   28013.5144
36600.583    0.7015     0.5974     39954       453352.0000   25850.3313  0.540       0.000      1.317            -0.0000      -0.0129   27847.9782
36900.259    0.7055     0.5974     40380       436836.0000   25464.9424  0.550       0.000      1.296            -0.0000      -0.0115   27691.0409
37200.341    0.7100     0.5974     40804       422924.0000   25095.0657  0.560       0.000      1.271            -0.0000      -0.0112   27540.1229
37500.298    0.7150     0.5974     41225       410140.0000   24741.9483  0.570       0.000      1.241            -0.0000      -0.0106   27394.2392
37800.281    0.7204     0.5974     41643       399672.0000   24405.3131  0.580       0.000      1.208            -0.0000      -0.0109   27252.3853
38100.291    0.7153     0.5974     42061       387156.0000   24086.3688  0.600       0.000      1.175            -0.0000      -0.0089   27113.8983
38400.468    0.7145     0.5974     42481       373524.0000   23786.0509  0.620       0.000      1.142            -0.0000      -0.0104   26978.2638
38700.466    0.7137     0.5974     42901       357708.0000   23503.8337  0.640       0.000      1.111            -0.0000      -0.0091   26845.0439
39000.023    0.7084     0.5974     43322       340884.0000   23239.4066  0.660       0.000      1.081            -0.0000      -0.0086   26714.1506
39300.515    0.6987     0.5974     43749       329652.0000   22992.6034  0.680       0.000      1.051            -0.0000      -0.0088   26586.2703
39600.302    0.6896     0.5974     44181       318004.0000   22772.1253  0.700       0.000      1.023            -0.0000      -0.0082   26469.7634
39900.585    0.6820     0.5974     44619       306560.0000   22568.3755  0.683       0.000      0.997            -0.0000      -0.0083   26361.5872
40200.540    0.6794     0.5974     45060       294904.0000   22373.1639  0.667       0.000      0.974            -0.0000      -0.0088   26259.4181
40500.616    0.6820     0.5974     45501       283376.0000   22183.7924  0.650       0.000      0.953            -0.0000      -0.0067   26161.5803
40800.205    0.6861     0.5974     45939       272652.0000   21998.7910  0.633       0.000      0.936            -0.0000      -0.0089   26067.3190
41100.381    0.6908     0.5974     46375       261068.0000   21815.9875  0.617       0.000      0.921            -0.0000      -0.0088   25975.5752
41400.580    0.6958     0.5974     46808       251160.0000   21634.5797  0.600       0.000      0.907            -0.0000      -0.0077   25885.9926
41700.169    0.7009     0.5974     47237       239296.0000   21453.0190  0.577       0.000      0.895            -0.0000      -0.0085   25798.2873
42000.582    0.7061     0.5974     47664       225920.0000   21268.9514  0.553       0.000      0.884            -0.0000      -0.0079   25711.7365
42300.250    0.7061     0.5974     48088       217844.0000   21083.0724  0.530       0.000      0.871            -0.0000      -0.0079   25626.5197
42600.636    0.7042     0.5974     48514       208628.0000   20894.4969  0.507       0.000      0.859            -0.0000      -0.0076   25542.0559
42900.264    0.7025     0.5974     48940       201252.0000   20704.2914  0.483       0.000      0.845            -0.0000      -0.0075   25458.6820
43200.568    0.7008     0.5974     49368       194172.0000   20511.7774  0.460       0.000      0.830            -0.0000      -0.0078   25376.0243
43500.168    0.6992     0.5974     49796       181336.0000   20319.1525  0.443       0.000      0.815            -0.0000      -0.0062   25294.5418
43800.488    0.6976     0.5974     50226       177044.0000   20126.7832  0.427       0.000      0.799            -0.0000      -0.0069   25213.9237
44100.155    0.6962     0.5974     50656       172672.0000   19935.7489  0.410       0.000      0.783            -0.0000      -0.0050   25134.5729
44400.584    0.6947     0.5974     51088       168140.0000   19745.4036  0.393       0.000      0.767            -0.0000      -0.0069   25056.1798
44700.401    0.6933     0.5974     51520       162748.0000   19556.8053  0.377       0.000      0.748            -0.0000      -0.0042   24979.1380
45000.325    0.6920     0.5974     51953       156204.0000   19369.5479  0.360       0.000      0.731            -0.0000      -0.0061   24903.2241
45300.372    0.6907     0.5974     52387       147444.0000   19186.0910  0.360       0.000      0.713            -0.0000      -0.0047   24828.3449
45600.559    0.6895     0.5974     52822       146516.0000   19008.8416  0.360       0.000      0.696            -0.0000      -0.0059   24754.3536
45900.216    0.6883     0.5974     53257       145752.0000   18838.1669  0.360       0.000      0.677            -0.0000      -0.0043   24681.3731
46200.049    0.6871     0.5974     53693       145080.0000   18673.4992  0.360       0.000      0.659            -0.0000      -0.0060   24609.0706
46500.075    0.6860     0.5974     54130       144624.0000   18514.7847  0.360       0.000      0.641            -0.0000      -0.0047   24537.4234
46800.308    0.6849     0.5974     54568       144132.0000   18361.8578  0.360       0.000      0.624            -0.0000      -0.0045   24466.3169
47100.062    0.6838     0.5974     55006       143880.0000   18250.9525  0.343       0.000      0.617            -0.0000      -0.0099   24436.7539
47400.028    0.6827     0.5974     55445       143852.0000   18140.5432  0.327       0.000      0.597            -0.0000      -0.0080   24407.6755
47700.223    0.6818     0.5974     55885       143964.0000   18030.4779  0.310       0.000      0.586            -0.0000      -0.0077   24379.0292
48000.666    0.6808     0.5974     56326       144048.0000   17920.5246  0.293       0.000      0.567            -0.0000      -0.0061   24350.7838
48300.008    0.6798     0.5974     56766       143924.0000   17811.0353  0.277       0.000      0.549            -0.0000      -0.0073   24323.0053
48600.303    0.6789     0.5974     57208       143780.0000   17701.2046  0.260       0.000      0.537            -0.0000      -0.0042   24295.5548
48900.204    0.6781     0.5974     57650       143644.0000   17592.5989  0.253       0.000      0.521            -0.0000      -0.0074   24268.4618
49200.397    0.6772     0.5974     58093       143528.0000   17485.8289  0.247       0.000      0.510            -0.0000      -0.0059   24241.3305
49500.216    0.6764     0.5974     58536       143256.0000   17380.3982  0.240       0.000      0.498            -0.0000      -0.0047   24213.8931
49800.347    0.6756     0.5974     58980       142952.0000   17275.5145  0.233       0.000      0.487            -0.0000      -0.0063   24185.8650
50100.130    0.6748     0.5974     59424       142544.0000   17171.2672  0.227       0.000      0.477            -0.0000      -0.0074   24157.3099
50400.247    0.6740     0.5974     59869       142128.0000   17067.4937  0.220       0.000      0.467            -0.0000      -0.0065   24128.2844
50700.037    0.6734     0.5974     60314       141284.0000   16924.7893  0.217       0.000      0.456            -0.0000      -0.0053   24058.0470
51000.188    0.6726     0.5974     60760       140452.0000   16784.2661  0.213       0.000      0.442            -0.0000      -0.0047   23987.4956
51300.041    0.6720     0.5974     61206       139752.0000   16645.9029  0.210       0.000      0.432            -0.0000      -0.0045   23916.8769
51600.274    0.6713     0.5974     61653       139236.0000   16509.6427  0.207       0.000      0.420            -0.0000      -0.0051   23846.0870
51900.224    0.6707     0.5974     62100       138776.0000   16375.8234  0.203       0.000      0.410            -0.0000      -0.0040   23775.3398
52200.570    0.6701     0.5974     62548       138160.0000   16244.0461  0.200       0.000      0.399            -0.0000      -0.0056   23704.5003
52500.648    0.6695     0.5974     62996       137468.0000   16115.4695  0.203       0.000      0.389            -0.0000      -0.0045   23633.7615
52800.465    0.6690     0.5974     63444       136932.0000   15990.9920  0.207       0.000      0.380            -0.0000      -0.0042   23563.1404
53100.032    0.6684     0.5974     63892       136416.0000   15870.5675  0.210       0.000      0.370            -0.0000      -0.0042   23492.6225
53400.021    0.6678     0.5974     64341       135876.0000   15753.9859  0.213       0.000      0.360            -0.0000      -0.0053   23422.0493
53700.437    0.6673     0.5974     64791       135484.0000   15641.1122  0.217       0.000      0.351            -0.0000      -0.0043   23351.4441
54000.620    0.6669     0.5974     65241       135004.0000   15532.1431  0.220       0.000      0.342            -0.0000      -0.0044   23280.9413
54300.577    0.6663     0.5974     65691       134644.0000   15426.0070  0.217       0.000      0.334            -0.0000      -0.0042   23210.5686
54600.312    0.6658     0.5974     66141       134240.0000   15321.5243  0.213       0.000      0.325            -0.0000      -0.0046   23140.2780
54900.500    0.6653     0.5974     66592       133656.0000   15218.4184  0.210       0.000      0.316            -0.0000      -0.0046   23069.9426
55200.480    0.6649     0.5974     67043       133280.0000   15116.8150  0.207       0.000      0.309            -0.0000      -0.0045   22999.7042
55500.256    0.6645     0.5974     67494       132804.0000   15016.6813  0.203       0.000      0.301            -0.0000      -0.0045   22929.5448
55800.499    0.6640     0.5974     67946       132464.0000   14917.5968  0.200       0.000      0.294            -0.0000      -0.0037   22859.3300
56100.550    0.6636     0.5974     68398       132060.0000   14819.2871  0.193       0.000      0.288            -0.0000      -0.0042   22789.1714
56400.415    0.6632     0.5974     68850       131568.0000   14721.2140  0.187       0.000      0.280            -0.0000      -0.0039   22719.1153
56700.098    0.6628     0.5974     69302       131116.0000   14624.0705  0.180       0.000      0.273            -0.0000      -0.0047   22649.9911
57000.269    0.6625     0.5974     69755       130676.0000   14529.0932  0.173       0.000      0.267            -0.0000      -0.0041   22583.2003
57300.269    0.6621     0.5974     70208       130212.0000   14437.2129  0.167       0.000      0.262            -0.0000      -0.0037   22519.6905
57600.102    0.6616     0.5974     70661       129768.0000   14348.0571  0.160       0.000      0.256            -0.0000      -0.0045   22459.1822
57900.436    0.6613     0.5974     71115       129288.0000   14261.6812  0.160       0.000      0.250            -0.0000      -0.0029   22400.8428
58200.612    0.6610     0.5974     71569       128960.0000   14178.7555  0.160       0.000      0.245            -0.0000      -0.0039   22344.3513
58500.635    0.6607     0.5974     72023       128496.0000   14098.9891  0.160       0.000      0.241            -0.0000      -0.0041   22289.5254
58800.510    0.6604     0.5974     72477       128128.0000   14022.1536  0.160       0.000      0.236            -0.0000      -0.0034   22236.1578
59100.240    0.6600     0.5974     72931       127676.0000   13947.9437  0.160       0.000      0.231            -0.0000      -0.0040   22184.0138
59400.490    0.6597     0.5974     73386       127288.0000   13875.9313  0.160       0.000      0.227            -0.0000      -0.0031   22132.7746
59700.604    0.6595     0.5974     73841       126968.0000   13805.5733  0.157       0.000      0.223            -0.0000      -0.0035   22082.3990
60000.583    0.6592     0.5974     74296       126524.0000   13736.2178  0.153       0.000      0.219            -0.0000      -0.0029   22032.8057
60300.432    0.6589     0.5974     74751       126132.0000   13667.6941  0.150       0.000      0.215            -0.0000      -0.0040   21983.8569
60600.155    0.6586     0.5974     75206       125736.0000   13599.9679  0.147       0.000      0.211            -0.0000      -0.0040   21935.5928
60900.412    0.6584     0.5974     75662       125300.0000   13532.9864  0.143       0.000      0.208            -0.0000      -0.0041   21888.0085
61200.550    0.6581     0.5974     76118       125056.0000   13466.9210  0.140       0.000      0.205            -0.0000      -0.0041   21841.3053
61500.570    0.6579     0.5974     76574       124780.0000   13401.3337  0.133       0.000      0.201            -0.0000      -0.0036   21795.5686
61800.477    0.6575     0.5974     77030       124468.0000   13335.6929  0.127       0.000      0.199            -0.0000      -0.0032   21750.7950
62100.272    0.6573     0.5974     77486       124176.0000   13269.9702  0.120       0.000      0.195            -0.0000      -0.0040   21707.0031
62400.616    0.6571     0.5974     77943       123912.0000   13203.9213  0.113       0.000      0.192            -0.0000      -0.0027   21664.0459
62700.200    0.6569     0.5974     78399       123540.0000   13137.6992  0.107       0.000      0.189            -0.0000      -0.0034   21621.9926
63000.337    0.6567     0.5974     78856       123320.0000   13070.9690  0.100       0.000      0.186            -0.0000      -0.0037   21580.6277
63300.375    0.6565     0.5974     79313       122976.0000   13004.8295  0.100       0.000      0.184            -0.0000      -0.0033   21540.0338
63600.314    0.6562     0.5974     79770       122600.0000   12940.3706  0.100       0.000      0.181            -0.0000      -0.0038   21500.3004
63900.159    0.6560     0.5974     80227       122344.0000   12877.6227  0.100       0.000      0.179            -0.0000      -0.0035   21461.5010
64200.567    0.6558     0.5974     80685       122088.0000   12816.4829  0.100       0.000      0.176            -0.0000      -0.0031   21423.6036
64500.229    0.6556     0.5974     81142       121792.0000   12757.2461  0.100       0.000      0.174            -0.0000      -0.0033   21386.8004
64800.459    0.6554     0.5974     81600       121568.0000   12699.5742  0.100       0.000      0.171            -0.0000      -0.0025   21350.8869
```

## tail $LF_WORK/run_aug2021_proto_fg_W1_1m_bi2_cfl35/results/res.mass

```
$ tail -n 120 /home/mgeldokla/scratch/lisflood/run_aug2021_proto_fg_W1_1m_bi2_cfl35/results/res.mass
29100.056    0.0848     0.0587     260209      284756.0000   78830.8239  13.833      0.000      14.486           -0.0000      -0.0000   86845.2023
29400.021    0.0849     0.0587     263742      281023.0000   78607.6906  14.007      0.000      14.658           -0.0000      -0.0000   86817.7057
29700.070    0.0850     0.0587     267272      277415.0000   78386.3021  14.180      0.000      14.821           -0.0000      -0.0000   86790.3365
30000.008    0.0851     0.0587     270797      274126.0000   78168.7812  14.353      0.000      14.978           -0.0000      -0.0000   86763.0998
30300.071    0.0852     0.0587     274320      271094.0000   77958.5605  14.527      0.000      15.129           -0.0000      -0.0000   86737.1615
30600.068    0.0853     0.0587     277839      268138.0000   77759.8407  14.700      0.000      15.272           -0.0000      -0.0000   86714.8558
30900.067    0.0853     0.0587     281355      265223.0000   77569.7658  14.833      0.000      15.391           -0.0000      -0.0000   86694.9035
31200.055    0.0854     0.0587     284868      262144.0000   77388.9496  14.967      0.000      15.492           -0.0000      -0.0000   86676.8584
31500.015    0.0855     0.0587     288378      259284.0000   77220.6850  15.100      0.000      15.586           -0.0000      -0.0000   86660.4339
31800.020    0.0855     0.0587     291886      256465.0000   77066.1748  15.233      0.000      15.677           -0.0000      -0.0000   86645.4086
32100.059    0.0856     0.0587     295392      253859.0000   76924.7961  15.367      0.000      15.774           -0.0000      -0.0000   86631.6089
32400.032    0.0857     0.0587     298895      251117.0000   76795.2639  15.500      0.000      15.872           -0.0000      -0.0000   86618.8922
32700.016    0.0857     0.0587     302396      248710.0000   76680.1377  15.660      0.000      15.980           -0.0000      -0.0000   86607.1284
33000.001    0.0858     0.0587     305895      246394.0000   76579.5546  15.820      0.000      16.099           -0.0000      -0.0000   86596.2166
33300.062    0.0858     0.0587     309393      244308.0000   76484.5160  15.980      0.000      16.266           -0.0000      -0.0000   86586.0647
33600.021    0.0859     0.0587     312888      242289.0000   76397.0781  16.140      0.000      16.369           -0.0000      -0.0000   86576.6037
33900.042    0.0859     0.0587     316382      240463.0000   76325.2719  16.300      0.000      16.487           -0.0000      -0.0000   86567.7653
34200.032    0.0859     0.0587     319874      238531.0000   76269.8123  16.460      0.000      16.590           -0.0000      -0.0000   86559.4853
34500.071    0.0860     0.0587     323365      236737.0000   76237.1610  16.703      0.000      16.746           -0.0000      -0.0000   86551.7100
34800.066    0.0860     0.0587     326854      234943.0000   76227.8094  16.947      0.000      16.920           -0.0000      -0.0000   86544.3982
35100.010    0.0861     0.0587     330341      233278.0000   76236.9794  17.190      0.000      17.109            0.0000       0.0000   86537.5088
35400.073    0.0861     0.0587     333828      231651.0000   76262.3750  17.433      0.000      17.302           -0.0000      -0.0000   86531.0056
35700.077    0.0861     0.0587     337313      230299.0000   76302.6636  17.677      0.000      17.497           -0.0000      -0.0000   86524.8608
36000.018    0.0862     0.0587     340796      228870.0000   76358.1725  17.920      0.000      17.690           -0.0000      -0.0000   86519.0448
36300.063    0.0862     0.0587     344279      227726.0000   76451.6163  18.380      0.000      17.971           -0.0000      -0.0000   86513.5321
36600.037    0.0862     0.0587     347760      226932.0000   76585.2114  18.840      0.000      18.329           -0.0000      -0.0000   86508.3014
36900.021    0.0862     0.0587     351240      226191.0000   76746.5723  19.300      0.000      18.702           -0.0000      -0.0000   86503.3319
37200.014    0.0862     0.0587     354719      224981.0000   76934.2843  19.760      0.000      19.075           -0.0000      -0.0000   86498.6066
37500.010    0.0863     0.0587     358197      223798.0000   77148.4343  20.220      0.000      19.447           -0.0000      -0.0000   86494.1071
37800.006    0.0863     0.0587     361674      222889.0000   77389.2694  20.680      0.000      19.818           -0.0000      -0.0000   86489.8200
38100.001    0.0863     0.0587     365150      222056.0000   77677.0116  21.336      0.000      20.273           -0.0000      -0.0000   86485.7323
38400.076    0.0863     0.0587     368626      221311.0000   78013.8325  21.993      0.000      20.791           -0.0000      -0.0000   86481.8276
38700.052    0.0855     0.0587     372117      220453.0000   78390.5171  22.650      0.000      21.317           -0.0000      -0.0000   86478.1025
39000.043    0.0845     0.0587     375647      219753.0000   78806.8432  23.307      0.000      21.840           -0.0000      -0.0000   86474.5379
39300.023    0.0836     0.0587     379215      218891.0000   79263.3857  23.963      0.000      22.362           -0.0000      -0.0000   86471.1278
39600.059    0.0828     0.0587     382821      218240.0000   79760.9206  24.620      0.000      22.882           -0.0000      -0.0000   86467.8570
39900.066    0.0822     0.0587     386459      217699.0000   80284.6725  25.107      0.000      23.315           -0.0000      -0.0000   86464.7229
40200.029    0.0815     0.0587     390124      217194.0000   80833.6995  25.593      0.000      23.702           -0.0000      -0.0000   86461.7146
40500.061    0.0809     0.0587     393817      216445.0000   81413.8741  26.080      0.000      24.084           -0.0000      -0.0000   86458.8266
40800.032    0.0804     0.0587     397536      215688.0000   82025.6450  26.567      0.000      24.465           -0.0000      -0.0000   86456.0514
41100.053    0.0798     0.0587     401282      215134.0000   82669.4559  27.053      0.000      24.845           -0.0000      -0.0000   86453.3814
41400.073    0.0793     0.0587     405054      214636.0000   83345.3066  27.540      0.000      25.225           -0.0000      -0.0000   86450.8131
41700.067    0.0790     0.0587     408844      214248.0000   84026.0404  27.733      0.000      25.463           -0.0000      -0.0000   86448.3414
42000.075    0.0788     0.0587     412645      213746.0000   84709.8597  27.927      0.000      25.620           -0.0000      -0.0000   86445.9608
42300.021    0.0786     0.0587     416456      213018.0000   85405.2165  28.120      0.000      25.774           -0.0000      -0.0000   86443.6650
42600.068    0.0784     0.0587     420279      212210.0000   86112.2556  28.313      0.000      25.932           -0.0000      -0.0000   86441.4513
42900.064    0.0782     0.0587     424112      211584.0000   86829.7402  28.507      0.000      26.092           -0.0000      -0.0000   86439.3159
43200.014    0.0779     0.0587     427955      210927.0000   87556.5905  28.700      0.000      26.256           -0.0000      -0.0000   86437.2561
43500.077    0.0780     0.0587     431804      210185.0000   88269.0935  28.647      0.000      26.305           -0.0000      -0.0000   86435.2672
43800.019    0.0780     0.0587     435650      209470.0000   88963.0286  28.593      0.000      26.295           -0.0000      -0.0000   86433.3426
44100.076    0.0780     0.0587     439496      208831.0000   89643.3802  28.540      0.000      26.292           -0.0000      -0.0000   86431.4851
44400.012    0.0781     0.0587     443339      208257.0000   90306.7832  28.487      0.000      26.301           -0.0000      -0.0000   86429.6901
44700.063    0.0781     0.0587     447182      207676.0000   90950.0353  28.433      0.000      26.322           -0.0000      -0.0000   86427.9512
45000.072    0.0781     0.0587     451023      206913.0000   91568.6994  28.380      0.000      26.358            0.0000       0.0000   86426.2703
45300.007    0.0783     0.0587     454858      206228.0000   92145.2453  28.180      0.000      26.335           -0.0000      -0.0000   86424.6431
45600.073    0.0785     0.0587     458686      205584.0000   92675.1580  27.980      0.000      26.284           -0.0000      -0.0000   86423.0681
45900.038    0.0787     0.0587     462504      204967.0000   93159.1560  27.780      0.000      26.240           -0.0000      -0.0000   86421.5432
46200.061    0.0788     0.0587     466314      204313.0000   93595.4624  27.580      0.000      26.202           -0.0000      -0.0000   86420.0662
46500.068    0.0790     0.0587     470115      203685.0000   93982.5706  27.380      0.000      26.167           -0.0000      -0.0000   86418.6341
46800.062    0.0792     0.0587     473907      203043.0000   94319.9957  27.180      0.000      26.133           -0.0000      -0.0000   86417.2468
47100.033    0.0795     0.0587     477688      202515.0000   94601.3472  26.910      0.000      26.064            0.0000       0.0000   86415.8993
47400.056    0.0797     0.0587     481457      202027.0000   94827.0391  26.640      0.000      25.971           -0.0000      -0.0000   86414.5921
47700.056    0.0800     0.0587     485213      201501.0000   95000.7483  26.370      0.000      25.871            0.0000       0.0000   86413.3247
48000.041    0.0803     0.0587     488956      200958.0000   95124.6470  26.100      0.000      25.763           -0.0000      -0.0000   86412.0917
48300.018    0.0806     0.0587     492686      200530.0000   95201.0730  25.830      0.000      25.648           -0.0000      -0.0000   86410.8950
48600.075    0.0808     0.0587     496404      200135.0000   95232.6069  25.560      0.000      25.523            0.0000       0.0000   86409.7334
48900.034    0.0812     0.0587     500107      199714.0000   95219.4409  25.263      0.000      25.376            0.0000       0.0000   86408.6043
49200.040    0.0815     0.0587     503796      199204.0000   95164.1929  24.967      0.000      25.213           -0.0000      -0.0000   86407.5077
49500.022    0.0818     0.0587     507470      198786.0000   95070.5350  24.670      0.000      25.040            0.0000       0.0000   86406.4412
49800.072    0.0821     0.0587     511130      198228.0000   94941.2553  24.373      0.000      24.857           -0.0000      -0.0000   86405.4040
50100.036    0.0825     0.0587     514774      197699.0000   94779.0947  24.077      0.000      24.666            0.0000       0.0000   86404.3967
50400.004    0.0828     0.0587     518403      197145.0000   94586.6279  23.780      0.000      24.466           -0.0000      -0.0000   86403.4162
50700.050    0.0832     0.0587     522018      196621.0000   94367.2493  23.493      0.000      24.263            0.0000       0.0000   86402.4601
51000.048    0.0834     0.0587     525619      196055.0000   94123.5233  23.207      0.000      24.055           -0.0000      -0.0000   86401.5321
51300.010    0.0835     0.0587     529214      195649.0000   93857.2566  22.920      0.000      23.840            0.0000       0.0000   86400.6269
51600.058    0.0836     0.0587     532805      195327.0000   93570.2538  22.633      0.000      23.619            0.0000       0.0000   86399.7457
51900.018    0.0838     0.0587     536389      194916.0000   93264.4916  22.347      0.000      23.393           -0.0000      -0.0000   86398.8875
52200.039    0.0839     0.0587     539967      194473.0000   92941.4442  22.060      0.000      23.161            0.0000       0.0000   86398.0496
52500.048    0.0840     0.0587     543538      194093.0000   92604.6783  21.797      0.000      22.937            0.0000       0.0000   86397.2328
52800.013    0.0840     0.0587     547108      193635.0000   92255.8714  21.533      0.000      22.713           -0.0000      -0.0000   86396.4381
53100.041    0.0840     0.0587     550680      193232.0000   91895.4752  21.270      0.000      22.487            0.0000       0.0000   86395.6635
53400.052    0.0840     0.0587     554253      192763.0000   91524.6969  21.007      0.000      22.257           -0.0000      -0.0000   86394.9041
53700.050    0.0839     0.0587     557827      192281.0000   91144.6363  20.743      0.000      22.022            0.0000       0.0000   86394.1649
54000.040    0.0839     0.0587     561402      191636.0000   90756.3006  20.480      0.000      21.785           -0.0000      -0.0000   86393.4436
54300.023    0.0839     0.0587     564978      191264.0000   90362.8708  20.240      0.000      21.556            0.0000       0.0000   86392.7405
54600.005    0.0839     0.0587     568555      190791.0000   89965.3938  20.000      0.000      21.330            0.0000       0.0000   86392.0511
54900.071    0.0838     0.0587     572134      190312.0000   89563.4881  19.760      0.000      21.104           -0.0000      -0.0000   86391.3802
55200.058    0.0838     0.0587     575713      189886.0000   89157.8928  19.520      0.000      20.876            0.0000       0.0000   86390.7250
55500.052    0.0838     0.0587     579293      189553.0000   88748.9786  19.280      0.000      20.646            0.0000       0.0000   86390.0854
55800.057    0.0838     0.0587     582874      189015.0000   88337.1659  19.040      0.000      20.415           -0.0000      -0.0000   86389.4579
56100.076    0.0837     0.0587     586456      188594.0000   87925.5017  18.827      0.000      20.194           -0.0000      -0.0000   86388.8457
56400.027    0.0837     0.0587     590038      188189.0000   87514.6778  18.613      0.000      19.981            0.0000       0.0000   86388.2483
56700.081    0.0837     0.0587     593622      187706.0000   87103.4189  18.400      0.000      19.769           -0.0000      -0.0000   86387.6622
57000.073    0.0837     0.0587     597206      187074.0000   86692.0584  18.187      0.000      19.556            0.0000       0.0000   86387.0900
57300.005    0.0837     0.0587     600790      186575.0000   86280.7214  17.973      0.000      19.343           -0.0000      -0.0000   86386.5284
57600.047    0.0837     0.0587     604376      186199.0000   85869.3738  17.760      0.000      19.129            0.0000       0.0000   86385.9797
57900.034    0.0836     0.0587     607962      185880.0000   85460.3853  17.567      0.000      18.923           -0.0000      -0.0000   86385.4430
58200.052    0.0836     0.0587     611549      185415.0000   85054.1808  17.373      0.000      18.722            0.0000       0.0000   86384.9166
58500.019    0.0836     0.0587     615136      185012.0000   84650.1247  17.180      0.000      18.522           -0.0000      -0.0000   86384.4003
58800.021    0.0836     0.0587     618724      184639.0000   84248.0537  16.987      0.000      18.322           -0.0000      -0.0000   86383.8968
59100.060    0.0836     0.0587     622313      184301.0000   83847.9883  16.793      0.000      18.122            0.0000       0.0000   86383.3999
59400.053    0.0836     0.0587     625902      183844.0000   83450.0142  16.600      0.000      17.922           -0.0000      -0.0000   86382.9173
59700.003    0.0836     0.0587     629491      183319.0000   83056.4561  16.430      0.000      17.732            0.0000       0.0000   86382.4409
60000.080    0.0836     0.0587     633082      182840.0000   82667.3648  16.260      0.000      17.549            0.0000       0.0000   86381.9743
60300.032    0.0835     0.0587     636672      182377.0000   82281.8026  16.090      0.000      17.368           -0.0000      -0.0000   86381.5182
60600.030    0.0835     0.0587     640263      181853.0000   81899.3398  15.920      0.000      17.189           -0.0000      -0.0000   86381.0705
60900.075    0.0835     0.0587     643855      181420.0000   81519.8749  15.750      0.000      17.008            0.0000       0.0000   86380.6304
61200.001    0.0835     0.0587     647446      181055.0000   81143.5509  15.580      0.000      16.829           -0.0000      -0.0000   86380.1998
61500.060    0.0835     0.0587     651039      180700.0000   80771.8335  15.430      0.000      16.658            0.0000       0.0000   86379.7779
61800.002    0.0835     0.0587     654631      180329.0000   80405.5377  15.280      0.000      16.493            0.0000       0.0000   86379.3635
62100.080    0.0835     0.0587     658225      179970.0000   80043.3031  15.130      0.000      16.329           -0.0000      -0.0000   86378.9574
62400.044    0.0835     0.0587     661818      179556.0000   79685.0999  14.980      0.000      16.167            0.0000       0.0000   86378.5574
62700.062    0.0835     0.0587     665412      179187.0000   79330.5248  14.830      0.000      16.005            0.0000       0.0000   86378.1662
63000.052    0.0835     0.0587     669006      178823.0000   78979.5727  14.680      0.000      15.843           -0.0000      -0.0000   86377.7801
63300.015    0.0835     0.0587     672600      178419.0000   78633.0967  14.540      0.000      15.686            0.0000       0.0000   86377.4027
63600.036    0.0835     0.0587     676195      177923.0000   78290.7854  14.400      0.000      15.534           -0.0000      -0.0000   86377.0336
63900.031    0.0834     0.0587     679790      177611.0000   77951.7681  14.260      0.000      15.384           -0.0000      -0.0000   86376.6687
64200.002    0.0834     0.0587     683385      177340.0000   77615.8890  14.120      0.000      15.233            0.0000       0.0000   86376.3114
64500.033    0.0834     0.0587     686981      176992.0000   77282.9304  13.980      0.000      15.084           -0.0000      -0.0000   86375.9601
64800.042    0.0834     0.0587     690577      176656.0000   76952.7708  13.840      0.000      14.935            0.0000       0.0000   86375.6134
```
