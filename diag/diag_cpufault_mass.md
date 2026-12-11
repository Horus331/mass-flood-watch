# Turing diagnostics: diag_cpufault_mass

2026-12-11T12:49:10Z on compute-2-07.int.turing.wpi.edu, job 2762729, repo a7128e824c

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
scavenger up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
scavenger up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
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
2769056 flood_queue short PENDING 0:00 20:00 (BeginTime) N/A
2762729 q_diag_cpufault_mass short RUNNING 0:18 30:00 compute-2-07 N/A
array tasks expanded: 2, job records: 2
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2769056 short     mgeldokl      61447          0         54      60388          5       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G down*
      1 gpu-4-14 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G draining@
      3 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G mixed-
      7 aswin-02 EPYC-7543 (null) reserved
      1 compute-2-05 EPYC-7543,AMD (null) allocated
      7 compute-2-01 EPYC-7543,AMD (null) mixed
      3 compute-3-02 EPYC-9654,AMD (null) allocated
      5 compute-3-01 EPYC-9654,AMD (null) mixed
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G mixed-
      2 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G mixed-
      1 compute-4-03 Intel,6767P (null) allocated
      1 compute-4-07 Intel,6767P (null) idle
      5 compute-4-01 Intel,6767P (null) mixed
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G reserved
      1 gpu-5-24 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G drained
     11 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed
      1 gpu-6-17 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G drained
      3 gpu-6-08 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G idle
     16 gpu-6-01 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed
      1 gpu-3-01 V100 gpu:V100:10(S:0-1),gpumem:no_consume:32G drained
      1 $ sinfo -N -p short -o %N %f %G %T --noheader
$ squeue -p short -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2413510 ttjokro 173679 N/A DependencyNeverSatisfied
2589697 zhuang5 158006 N/A Dependency
2210407 zhuang5 158006 N/A DependencyNeverSatisfied
2210346 zhuang5 158006 N/A DependencyNeverSatisfied
2422034 bluitel 145721 N/A DependencyNeverSatisfied
2684774 vajagadeesh 111194 N/A DependencyNeverSatisfied
2426714 aakarande 107230 N/A DependencyNeverSatisfied
2426715 aakarande 107228 N/A Dependency
2426647 aakarande 107228 N/A DependencyNeverSatisfied
2691966 vajagadeesh 104627 N/A DependencyNeverSatisfied
2692331 vajagadeesh 104386 N/A DependencyNeverSatisfied
2694798 vajagadeesh 102718 N/A DependencyNeverSatisfied
2618167_4 rvwani 97980 gres/gpu:4 Resources
2618167_5 rvwani 95175 gres/gpu:4 Resources
2712496 mataeikachooei 87334 gres/gpu:4 Priority
2596010_11 rvwani 85115 gres/gpu:4 Priority
2727846 wzhao8 80854 gres/gpu:1,gres/gpumem:44G Priority
2618167_7 rvwani 80356 gres/gpu:4 Priority
2618167_1 rvwani 80354 gres/gpu:4 Priority
2716979_[0-5] pgundu 80211 gres/gpu:H200:1 Priority
2618870 oiguest 76796 gres/gpu:1 Dependency
2618869 oiguest 76796 gres/gpu:1 Dependency
2618868 oiguest 76796 gres/gpu:1 Dependency
2618867 oiguest 76796 gres/gpu:1 Dependency
2618866 oiguest 76796 gres/gpu:1 DependencyNeverSatisfied
2768816_[1-4] mttimko 75810 N/A Dependency
2768830 mttimko 75791 N/A Dependency
2768829 mttimko 75791 N/A Dependency
2768827 mttimko 75791 N/A Dependency
2768826 mttimko 75791 N/A Dependency
2768825_[1-54%28] mttimko 75790 N/A Dependency
2768835 mttimko 75788 N/A Dependency
2768833 mttimko 75788 N/A Dependency
2768831 mttimko 75788 N/A Dependency
2768828 mttimko 75788 N/A Dependency
2725681_[0-19] adfield 73117 gres/gpu:A100:1 DependencyNeverSatisfied
2725682 adfield 73117 N/A DependencyNeverSatisfied
2670686_0 rvwani 64821 gres/gpu:4 Priority
2722879 ajamali 64034 gres/gpu:H200:1 Priority
2724382 ajamali 62941 gres/gpu:H200:1 Priority
2725017 ajamali 62634 gres/gpu:H200:1 Priority
2725335 ajamali 62460 gres/gpu:H200:1 Priority
2764331_[4,6,8%3] cpinciroli 62150 N/A Dependency
2726176 ajamali 61844 gres/gpu:H200:1 Priority
2726959 ajamali 61515 gres/gpu:H200:1 Priority
2769056 mgeldokla 61447 N/A BeginTime
2727233 ajamali 61364 gres/gpu:H200:1 Priority
2767973_[1] ypei 59967 N/A Dependency
2735815_5 egsmith 57351 gres/gpu:1 Dependency
2735815_4 egsmith 57351 gres/gpu:1 Dependency
2735815_3 egsmith 57351 gres/gpu:1 Dependency
2735815_2 egsmith 57351 gres/gpu:1 Dependency
2735815_1 egsmith 57351 gres/gpu:1 Dependency
2735815_0 egsmith 57351 gres/gpu:1 Dependency
2735814_[0-5%2] egsmith 57351 gres/gpu:1 Dependency
2735813_[0-5%6] egsmith 57351 gres/gpu:1 Dependency
2735812_[0-5%6] egsmith 57351 gres/gpu:1 Dependency
2735811_[0-5%6] egsmith 57351 gres/gpu:1 Dependency
2733301 rsaadatifard 57190 gres/gpu:4 None
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2768817 mttimko 84807 N/A Dependency
2768836 mttimko 84787 N/A Dependency
2755315 egsmith 59418 gres/gpu:V100:1 Nodes required for job are DOWN, DRAINED or reserved for jobs in higher priority partitions
2734654 qli7 24025 gres/gpu:H200:1 Priority
2763134 kle6 17616 gres/gpu:1 Dependency
2763135 kle6 17615 gres/gpu:1 Dependency
2765214 dsingh1 15115 gres/gpu:1,gres/gpumem:40G Dependency
2751495 dsingh1 13 N/A Dependency
2751494_[10-11] dsingh1 1 gres/gpu:1,gres/gpumem:24G QOSMaxGRESPerUser
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
     27 N/A compute-3-07
     24 N/A compute-3-04
     20 N/A compute-3-03
     15 N/A compute-3-08
     10 N/A compute-3-05
     10 N/A compute-2-07
      8 N/A compute-2-05
      8 N/A compute-2-02
      7 N/A compute-4-02
      7 N/A compute-2-06
      5 N/A compute-3-01
      5 N/A compute-2-03
      4 gres/gpu:1 gpu-5-28
      4 gres/gpu:1 gpu-5-22
      4 gres/gpu:1 gpu-5-21
      3 gres/gpu:A100:1 gpu-4-12
      3 gres/gpu:1 gpu-5-42
      3 gres/gpu:1 gpu-5-41
      3 gres/gpu:1 gpu-5-23
      3 N/A compute-2-01
      2 gres/gpu:4 gpu-5-31
      2 gres/gpu:1,gres/gpumem:80G gpu-6-01
      2 gres/gpu:1 gpu-6-20
      2 gres/gpu:1 gpu-6-05
      2 gres/gpu:1 gpu-5-44
      2 gres/gpu:1 gpu-5-25
      2 N/A compute-2-04
      1 gres/gpu:rtx_pro_6000_b:1 gpu-6-12
      1 gres/gpu:H200:1 gpu-5-32
      1 gres/gpu:A100:1 gpu-4-15
$ sinfo -p short -N -o %N %G %C %T --noheader
aswin-02 (null) 0/64/0/64 reserved
aswin-03 (null) 0/64/0/64 reserved
aswin-04 (null) 0/64/0/64 reserved
aswin-05 (null) 0/64/0/64 reserved
aswin-06 (null) 0/64/0/64 reserved
aswin-07 (null) 0/64/0/64 reserved
aswin-08 (null) 0/64/0/64 reserved
compute-2-01 (null) 37/27/0/64 mixed
compute-2-02 (null) 62/2/0/64 mixed
compute-2-03 (null) 47/17/0/64 mixed
compute-2-04 (null) 32/32/0/64 mixed
compute-2-05 (null) 64/0/0/64 allocated
compute-2-06 (null) 40/24/0/64 mixed
compute-2-07 (null) 63/1/0/64 mixed
compute-2-08 (null) 18/46/0/64 mixed
compute-3-01 (null) 156/36/0/192 mixed
compute-3-02 (null) 192/0/0/192 allocated
compute-3-03 (null) 190/2/0/192 mixed
compute-3-04 (null) 152/40/0/192 mixed
compute-3-05 (null) 192/0/0/192 allocated
compute-3-06 (null) 153/39/0/192 mixed
compute-3-07 (null) 156/36/0/192 mixed
compute-3-08 (null) 192/0/0/192 allocated
compute-4-01 (null) 96/32/0/128 mixed
compute-4-02 (null) 100/28/0/128 mixed
compute-4-03 (null) 128/0/0/128 allocated
compute-4-05 (null) 3/125/0/128 mixed
compute-4-06 (null) 8/120/0/128 mixed
compute-4-07 (null) 0/128/0/128 idle
compute-4-08 (null) 30/98/0/128 mixed
gpu-3-01 gpu:V100:10(S:0-1),gpumem:no_consume:32G 0/0/80/80 drained
gpu-4-11 gpu:A100:4,gpumem:no_consume:80G 44/20/0/64 mixed-
gpu-4-12 gpu:A100:4,gpumem:no_consume:80G 37/27/0/64 mixed-
gpu-4-14 gpu:A100:4,gpumem:no_consume:80G 1/0/63/64 draining@
gpu-4-15 gpu:A100:4,gpumem:no_consume:80G 40/24/0/64 mixed-
gpu-5-11 gpu:H100:4(S:0-1),gpumem:no_consume:80G 16/112/0/128 mixed-
gpu-5-21 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 26/70/0/96 mixed
gpu-5-22 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 52/44/0/96 mixed
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 38/58/0/96 mixed
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 drained
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 10/86/0/96 mixed
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 14/82/0/96 mixed
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 8/88/0/96 mixed
gpu-5-28 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 32/64/0/96 mixed
gpu-5-31 gpu:H200:8(S:0-1),gpumem:no_consume:141G 32/96/0/128 mixed-
gpu-5-32 gpu:H200:8(S:0-1),gpumem:no_consume:141G 24/104/0/128 mixed-
gpu-5-41 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 24/72/0/96 mixed
gpu-5-42 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 68/28/0/96 mixed
gpu-5-43 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 8/88/0/96 mixed
gpu-5-44 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 14/82/0/96 mixed
gpu-6-01 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-02 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed
gpu-6-03 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-04 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed
gpu-6-05 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-06 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-07 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 4/92/0/96 mixed
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/96/0/96 idle
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 18/78/0/96 mixed
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 34/62/0/96 mixed
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 18/78/0/96 mixed
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed
gpu-6-14 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/96/0/96 idle
gpu-6-15 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 4/92/0/96 mixed
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 drained
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/96/0/96 idle
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 4/92/0/96 mixed
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 0/96/0/96 reserved
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 0/0/112/112 down*
```

## tail $LF_WORK/run_aug2021_proto_fg_W1_2m_barec/results/res.mass

```
$ tail -n 400 /home/mgeldokla/scratch/lisflood/run_aug2021_proto_fg_W1_2m_barec/results/res.mass
Time         Tstep      MinTstep   NumTsteps    Area         Vol         Qin         Hds        Qout          Qerror       Verror       Rain-(Inf+Evap)
0.873        0.8734     1.0000     1            65360.0000   15575.5520  4.360       0.000      9.102            -0.1908     -57.2300       0.0000
300.229      0.3294     0.2856     876         107680.0000   16980.0670  3.824       0.000      3.179            -4.2616   -1278.4661       0.0000
600.309      0.3709     0.2856     1736        104652.0000   17801.6688  3.287       0.000      3.819            -2.6205    -786.1538       0.0000
900.309      0.3662     0.2856     2568        101856.0000   18137.9991  2.750       0.000      4.501            -2.4713    -741.3955       0.0000
1200.089     0.3808     0.2856     3392         96860.0000   18222.4378  2.214       0.000      4.903            -3.2366    -970.9798       0.0000
1500.082     0.3680     0.2856     4204         92400.0000   18476.0076  1.677       0.000      4.068            -3.5137   -1054.1095       0.0000
1800.312     0.3626     0.2856     5025         90240.0000   18887.4808  1.140       0.000      4.297            -3.9986   -1199.5796       0.0000
2100.264     0.3558     0.2856     5872         86916.0000   19359.6348  1.097       0.000      4.783            -4.9230   -1476.8996       0.0000
2400.188     0.3290     0.2856     6740         83340.0000   19756.9608  1.053       0.000      4.998            -5.1910   -1557.3107       0.0000
2700.244     0.3285     0.2856     7633         79764.0000   20415.2948  1.010       0.000      5.869            -6.5167   -1955.0012       0.0000
3000.194     0.3274     0.2856     8541         78268.0000   20658.7368  0.967       0.000      6.196            -6.0159   -1804.7672       0.0000
3300.255     0.3300     0.2856     9461         76852.0000   21067.1843  0.923       0.000      6.662            -6.7563   -2026.8854       0.0000
3600.031     0.3288     0.2856     10391        75828.0000   21490.8301  0.880       0.000      6.784            -7.1037   -2131.1227       0.0000
3900.112     0.3226     0.2856     11335        74176.0000   21788.0625  0.880       0.000      6.857            -7.0113   -2103.3771       0.0000
4200.277     0.3010     0.2845     12293        72884.0000   22347.7774  0.880       0.000      7.310            -7.9173   -2375.1883       0.0000
4500.076     0.3180     0.2845     13250        71508.0000   22540.7080  0.880       0.000      7.167            -7.0533   -2116.0035       0.0000
4800.205     0.2996     0.2736     14212        70440.0000   22905.3610  0.880       0.000      7.412            -7.4972   -2249.1642       0.0000
5100.177     0.3128     0.2736     15181        69256.0000   23325.9638  0.880       0.000      7.645            -7.9852   -2395.5484       0.0000
5400.113     0.3050     0.2682     16154        68060.0000   23656.8947  0.880       0.000      7.787            -7.9778   -2393.3303       0.0000
5700.197     0.3071     0.2682     17128        67688.0000   23797.5918  0.887       0.000      6.876            -7.2048   -2161.4481       0.0000
6000.181     0.3042     0.2682     18112        67948.0000   24515.4183  0.893       0.000      7.935            -9.1916   -2757.4885       0.0000
6300.217     0.3037     0.2682     19105        68204.0000   24804.4499  0.900       0.000      8.349            -8.3274   -2498.2277       0.0000
6600.156     0.2983     0.2682     20107        68420.0000   25235.7431  0.907       0.000      7.950            -8.8866   -2665.9664       0.0000
6900.201     0.2907     0.2682     21112        68848.0000   25702.8967  0.913       0.000      8.751            -9.1211   -2736.3262       0.0000
7200.122     0.2982     0.2657     22128        69760.0000   26149.6909  0.920       0.000      8.774            -9.6013   -2880.3989       0.0000
7500.024     0.2904     0.2657     23148        70076.0000   26399.1480  0.913       0.000      8.706            -8.8676   -2660.2831      25.7793
7800.129     0.3007     0.2657     24167        71124.0000   26727.6281  0.907       0.000      8.859            -9.0210   -2706.2903      51.5760
8100.235     0.2891     0.2657     25186        71336.0000   27205.4326  0.900       0.000      9.449            -9.9280   -2978.3952      77.3728
8400.073     0.2741     0.2617     26214        71004.0000   28900.9432  0.893       0.000      9.823           -14.2269   -4268.0629     103.1466
8700.154     0.2414     0.2404     27337        70372.0000   32484.3446  0.887       0.000      9.072           -20.5924   -6177.7208     128.9412
9000.185     0.2446     0.2248     28546        70756.0000   35398.6107  0.880       0.000      7.551           -16.9896   -5096.8671     154.7316
9300.045     0.2330     0.2059     29814        71740.0000   39528.2942  0.867       0.000      7.447           -20.1033   -6030.9929     180.5072
9600.206     0.2359     0.2055     31116        72808.0000   43287.3625  0.853       0.000      9.982           -20.0781   -6023.4214     206.3087
9900.184     0.2198     0.2055     32440        73988.0000   46331.1964  0.840       0.000      13.008          -20.8350   -6250.5100     232.0945
10200.205    0.2266     0.2015     33776        75228.0000   49017.5309  0.827       0.000      15.426          -22.4156   -6724.6707     257.8840
10500.084    0.2176     0.1982     35139        78204.0000   53375.4319  0.813       0.000      18.968          -30.7104   -9213.1246     283.6613
10800.030    0.2202     0.1906     36543        82916.0000   57980.3009  0.800       0.000      21.391          -34.4481  -10334.4292     309.4444
11100.151    0.2171     0.1906     37974        90860.0000   61946.6828  0.790       0.000      23.551          -34.7534  -10426.0167     348.0098
11400.168    0.2137     0.1865     39415        96632.0000   65965.6489  0.780       0.000      24.137          -36.3884  -10916.5268     386.5621
11700.131    0.2054     0.1818     40866       100380.0000   69816.3482  0.770       0.000      25.010          -36.3975  -10919.2382     425.1074
12000.122    0.2071     0.1789     42324       103524.0000   73499.5594  0.760       0.000      27.928          -37.9763  -11392.8850     463.6562
12300.047    0.2050     0.1789     43784       105968.0000   75722.4061  0.750       0.000      30.999          -36.2442  -10873.2561     502.1966
12600.027    0.2017     0.1789     45250       107816.0000   77470.3021  0.740       0.000      33.191          -37.2523  -11175.6846     540.7440
12900.088    0.2069     0.1789     46729       109372.0000   79660.6944  0.733       0.000      35.026          -40.6736  -12202.0936     579.3019
13200.043    0.1993     0.1789     48235       112068.0000   84959.4949  0.727       0.000      36.587          -52.3602  -15708.0529     617.8461
13500.120    0.1969     0.1780     49769       116584.0000   89774.9942  0.720       0.000      42.030          -54.2086  -16262.5792     656.4060
13800.101    0.1955     0.1773     51312       119484.0000   92884.6104  0.713       0.000      47.377          -54.1164  -16234.9178     694.9536
14100.185    0.1995     0.1709     52869       122308.0000   95442.3823  0.707       0.000      50.476          -56.7651  -17029.5417     733.5144
14400.048    0.1987     0.1665     54438       125080.0000   98299.3635  0.700       0.000      52.394          -60.1155  -18034.6351     772.0469
14700.162    0.1906     0.1665     56018       147460.0000  103113.7118  0.783       0.000      56.752          -61.6075  -18482.2406    3283.2817
15000.072    0.1896     0.1665     57599       160412.0000  105975.8544  0.867       0.000      59.887          -58.7657  -17629.7156    5792.8028
15300.097    0.1899     0.1665     59181       176720.0000  109319.3877  0.950       0.000      59.773          -62.0927  -18627.8242    8303.2917
15600.012    0.1890     0.1665     60765       212736.0000  111440.6424  1.033       0.000      60.863          -59.3676  -17810.2676   10812.8545
15900.170    0.1852     0.1665     62358       258704.0000  113727.7765  1.117       0.000      60.889          -59.0059  -17701.7707   13324.4535
16200.041    0.1888     0.1665     63953       302044.0000  116424.0168  1.200       0.000      61.158          -60.7723  -18231.6825   15833.6538
16500.067    0.1800     0.1665     65552       340180.0000  119348.2404  1.393       0.000      62.697          -62.4639  -18739.1698   18344.1515
16800.039    0.1864     0.1665     67145       370832.0000  120676.0680  1.587       0.000      63.255          -57.8887  -17366.5968   20854.1946
17100.149    0.1919     0.1665     68742       396944.0000  122801.7616  1.780       0.000      63.861          -60.7397  -18221.8966   23365.3946
17400.070    0.1890     0.1665     70347       420128.0000  125992.8453  1.973       0.000      65.583          -65.6475  -19694.2609   25875.0099
17700.019    0.1933     0.1614     71951       440908.0000  129146.6272  2.167       0.000      68.340          -67.1269  -20138.0681   28384.8551
18000.134    0.1800     0.1614     73567       459264.0000  130571.6500  2.360       0.000      69.119          -63.4046  -19021.3914   30896.0993
18300.083    0.1870     0.1614     75175       512736.0000  136991.9083  2.687       0.000      68.918          -71.7276  -21518.2717   35782.2290
18600.021    0.1850     0.1614     76813       581268.0000  155000.8798  3.013       0.000      71.348         -110.5266  -33157.9748   40668.1833
18900.123    0.1522     0.1424     78584       647228.0000  174784.1747  3.340       0.000      78.012         -122.9427  -36882.8220   45556.7997
19200.037    0.1522     0.1380     80518       715720.0000  200253.5126  3.667       0.000      77.557         -140.7253  -42217.5849   50442.3640
19500.028    0.1494     0.1349     82542       775108.0000  220012.8264  3.993       0.000      71.217         -124.8286  -37448.5894   55329.1751
19800.083    0.1414     0.1289     84613       823764.0000  247796.1730  4.320       0.000      66.599         -139.7183  -41915.5048   60217.0277
20100.137    0.1421     0.1289     86725       863164.0000  278154.3021  4.813       0.000      77.583         -151.2394  -45371.8060   65104.8710
20400.100    0.1401     0.1276     88857       894860.0000  305381.7903  5.307       0.000      101.835        -158.6571  -47597.1172   69991.2356
20700.061    0.1372     0.1276     91000       920576.0000  322436.1193  5.800       0.000      122.389        -147.4722  -44241.6501   74877.5518
21000.041    0.1342     0.1262     93163       943496.0000  339447.8643  6.293       0.000      133.806        -163.4076  -49022.2679   79764.1835
21300.125    0.1387     0.1238     95340       962512.0000  351563.4345  6.787       0.000      147.475        -157.6918  -47307.5460   84652.5165
21600.073    0.1373     0.1238     97518       977404.0000  361057.4033  7.280       0.000      159.146        -162.8823  -48864.6858   89538.6341
21900.107    0.1402     0.1238     99701       906428.0000  360702.5644  7.617       0.000      163.667        -151.5541  -45466.2409   89538.6341
22200.012    0.1417     0.1238     101882      839320.0000  359977.7991  7.953       0.000      165.908        -155.8869  -46766.0637   89538.6341
22500.057    0.1388     0.1214     104064      786120.0000  358429.5622  8.290       0.000      164.674        -152.9374  -45881.2305   89538.6341
22800.080    0.1402     0.1214     106247      742528.0000  359415.9160  8.627       0.000      166.644        -160.8234  -48247.0072   89538.6341
23100.124    0.1403     0.1214     108431      704744.0000  360294.2439  8.963       0.000      167.397        -160.6544  -48196.3305   89538.6341
23400.053    0.1369     0.1214     110614      671724.0000  359660.5650  9.300       0.000      167.880        -155.7729  -46731.8619   89538.6341
23700.035    0.1373     0.1214     112796      643252.0000  359890.5211  9.443       0.000      167.489        -160.3680  -48110.3986   89538.6341
24000.016    0.1392     0.1214     114981      620132.0000  361587.0582  9.587       0.000      167.103        -163.3620  -49008.5900   89538.6341
24300.081    0.1380     0.1214     117166      598888.0000  360589.6590  9.730       0.000      170.590        -156.5737  -46972.1186   89538.6341
24600.088    0.1322     0.1214     119350      580252.0000  361577.2645  9.873       0.000      168.894        -163.3179  -48995.3679   89538.6341
24900.050    0.1410     0.1214     121541      565184.0000  362555.7982  10.017      0.000      170.009        -161.8703  -48561.0797   89538.6341
25200.121    0.1372     0.1214     123724      550384.0000  360810.3962  10.160      0.000      171.809        -156.2727  -46881.8188   89538.6341
25500.119    0.1393     0.1214     125910      537396.0000  361118.1549  10.430      0.000      169.475        -161.0704  -48321.1168   89538.6341
25800.038    0.1341     0.1209     128094      525656.0000  360810.4649  10.700      0.000      170.219        -158.0504  -47415.1317   89538.6341
26100.050    0.1405     0.1202     130283      515648.0000  361581.9090  10.970      0.000      168.632        -161.8030  -48540.8999   89538.6341
26400.113    0.1408     0.1202     132463      506180.0000  359168.3664  11.240      0.000      172.244        -150.6246  -45187.3657   89538.6341
26700.062    0.1363     0.1202     134641      497928.0000  358090.1934  11.510      0.000      166.934        -154.1829  -46254.8560   89538.6341
27000.075    0.1354     0.1202     136821      490616.0000  358295.5010  11.780      0.000      166.002        -155.4090  -46622.7062   89538.6341
27300.051    0.1401     0.1202     139004      484260.0000  359840.0660  12.093      0.000      167.021        -159.0991  -47729.7335   89538.6341
27600.034    0.1396     0.1202     141189      478436.0000  362671.8029  12.407      0.000      166.720        -163.9354  -49180.6064   89538.6341
27900.070    0.1368     0.1202     143374      473068.0000  363276.6002  12.720      0.000      169.904        -157.6712  -47301.3480   89538.6341
28200.050    0.1396     0.1202     145558      468860.0000  364677.6739  13.033      0.000      169.836        -160.9705  -48291.1497   89538.6341
28500.095    0.1396     0.1202     147743      464428.0000  364183.2434  13.347      0.000      172.714        -156.3625  -46908.7618   89538.6341
28800.098    0.1367     0.1202     149929      460324.0000  364570.4137  13.660      0.000      171.418        -160.0562  -48016.8533   89538.6341
29100.052    0.1394     0.1202     152112      456420.0000  364695.4995  13.833      0.000      171.153        -158.6688  -47600.6527   89538.6341
29400.057    0.1354     0.1202     154299      453120.0000  366657.4688  14.007      0.000      171.207        -163.8148  -49144.4474   89538.6341
29700.127    0.1383     0.1202     156485      449268.0000  365471.8669  14.180      0.000      173.739        -153.4304  -46029.1167   89538.6341
30000.076    0.1382     0.1202     158666      445696.0000  364157.2951  14.353      0.000      171.212        -154.0042  -46201.2665   89538.6341
30300.062    0.1400     0.1202     160845      441716.0000  362079.4825  14.527      0.000      170.554        -149.9187  -44975.6075   89538.6341
30600.009    0.1403     0.1202     163023      438584.0000  363119.9764  14.700      0.000      168.538        -158.8961  -47668.8306   89538.6341
30900.014    0.1408     0.1202     165208      436480.0000  366745.8023  14.833      0.000      169.565        -165.8397  -49751.9001   89538.6341
31200.130    0.1421     0.1197     167391      434264.0000  368417.9252  14.967      0.000      171.033        -160.6251  -48187.5161   89538.6341
31500.132    0.1376     0.1197     169578      431828.0000  370096.6086  15.100      0.000      172.515        -162.7963  -48838.8921   89538.6341
31800.039    0.1377     0.1197     171761      429440.0000  368838.5493  15.233      0.000      173.966        -154.5404  -46362.1134   89538.6341
32100.041    0.1412     0.1197     173946      426808.0000  367500.9395  15.367      0.000      171.425        -153.0149  -45904.4626   89538.6341
32400.002    0.1412     0.1197     176131      424868.0000  367430.8618  15.500      0.000      172.063        -157.1188  -47135.6330   89538.6341
32700.008    0.1425     0.1197     178312      422808.0000  368518.0274  15.660      0.000      172.232        -160.3908  -48117.2476   89538.6341
33000.095    0.1432     0.1197     180498      421464.0000  369778.3274  15.820      0.000      171.542        -159.4714  -47841.4111   89538.6341
33300.137    0.1397     0.1197     182684      419344.0000  370717.0384  15.980      0.000      174.113        -160.5976  -48179.2843   89538.6341
33600.073    0.1361     0.1197     184873      418028.0000  372092.8239  16.140      0.000      172.696        -161.2933  -48388.0017   89538.6341
33900.036    0.1400     0.1197     187056      416224.0000  370871.0466  16.300      0.000      174.472        -153.7100  -46112.9890   89538.6341
34200.026    0.1379     0.1197     189239      414248.0000  370498.8619  16.460      0.000      173.832        -156.5642  -46969.2524   89538.6341
34500.046    0.1421     0.1197     191423      412804.0000  371067.0020  16.703      0.000      173.844        -158.4937  -47548.1054   89538.6341
34800.041    0.1373     0.1197     193609      411868.0000  374212.3510  16.947      0.000      173.554        -167.5183  -50255.4783   89538.6341
35100.083    0.1359     0.1197     195796      410984.0000  374363.7995  17.190      0.000      176.736        -159.0012  -47700.3546   89538.6341
35400.024    0.1411     0.1197     197981      409652.0000  373475.0879  17.433      0.000      177.097        -157.5880  -47276.3906   89538.6341
35700.128    0.1390     0.1197     200168      408720.0000  374425.2017  17.677      0.000      175.845        -162.3366  -48700.9767   89538.6341
36000.093    0.1387     0.1197     202352      406864.0000  372217.3196  17.920      0.000      177.532        -151.8053  -45541.5924   89538.6341
36300.094    0.1320     0.1197     204532      405672.0000  371330.1763  18.380      0.000      173.853        -153.8533  -46155.9889   89538.6341
36600.143    0.1434     0.1197     206716      405196.0000  373043.1285  18.840      0.000      175.309        -161.1313  -48339.3873   89538.6341
36900.126    0.1363     0.1197     208899      404564.0000  374036.1524  19.300      0.000      175.119        -159.4765  -47842.9605   89538.6341
37200.089    0.1361     0.1197     211086      404060.0000  374774.8441  19.760      0.000      176.794        -159.4848  -47845.4438   89538.6341
37500.108    0.1390     0.1197     213268      403324.0000  374111.0777  20.220      0.000      178.400        -155.0804  -46524.1273   89538.6341
37800.008    0.1452     0.1197     215451      402904.0000  375317.5529  20.680      0.000      175.069        -160.4101  -48123.0317   89538.6341
38100.093    0.1352     0.1197     217639      402788.0000  377062.3715  21.337      0.000      178.503        -161.4596  -48437.8880   89538.6341
38400.074    0.1412     0.1197     219820      401980.0000  375769.4146  21.993      0.000      180.482        -153.7568  -46127.0418   89538.6341
38700.072    0.1411     0.1197     222006      401544.0000  376467.3630  22.650      0.000      179.377        -159.7623  -47928.6815   89538.6341
39000.087    0.1375     0.1197     224189      401484.0000  376811.1402  23.307      0.000      179.970        -157.4253  -47227.5792   89538.6341
39300.093    0.1374     0.1197     226371      400940.0000  377509.2283  23.963      0.000      180.090        -158.6773  -47603.1949   89538.6341
39600.139    0.1415     0.1197     228557      401240.0000  379280.0539  24.620      0.000      179.861        -160.8755  -48262.6380   89538.6341
39900.057    0.1397     0.1197     230742      400796.0000  380474.1806  25.107      0.000      183.086        -160.8237  -48247.1054   89538.6341
40200.082    0.1398     0.1197     232931      400724.0000  381208.5795  25.593      0.000      181.045        -159.3302  -47799.0733   89538.6341
40500.118    0.1377     0.1197     235116      400516.0000  381183.0535  26.080      0.000      184.165        -157.2581  -47177.4182   89538.6341
40800.121    0.1377     0.1197     237302      400212.0000  380759.3882  26.567      0.000      183.072        -155.8962  -46768.8683   89538.6341
41100.086    0.1436     0.1197     239486      399900.0000  380100.9578  27.053      0.000      182.128        -154.7081  -46412.4275   89538.6341
41400.005    0.1390     0.1197     241673      399812.0000  381982.3329  27.540      0.000      181.773        -160.5646  -48169.3705   89538.6341
41700.074    0.1347     0.1197     243860      399944.0000  383672.9416  27.733      0.000      186.192        -161.6706  -48501.1946   89538.6341
42000.129    0.1395     0.1197     246049      400292.0000  385925.6076  27.927      0.000      186.707        -165.4090  -49622.7092   89538.6341
42300.018    0.1361     0.1197     248239      400096.0000  385849.1584  28.120      0.000      188.201        -158.7031  -47610.9243   89538.6341
42600.020    0.1394     0.1197     250426      399396.0000  385065.7038  28.313      0.000      187.281        -156.8316  -47049.4766   89538.6341
42900.109    0.1380     0.1197     252615      399516.0000  384783.9597  28.507      0.000      186.006        -156.5869  -46976.0607   89538.6341
43200.006    0.1357     0.1197     254799      399324.0000  384829.2255  28.700      0.000      185.799        -157.4161  -47224.8255   89538.6341
43500.006    0.1352     0.1197     256987      399112.0000  385241.8770  28.647      0.000      184.726        -158.4057  -47521.7157   89538.6341
43800.005    0.1369     0.1197     259173      399168.0000  386215.0411  28.593      0.000      185.774        -160.4314  -48129.4335   89538.6341
44100.060    0.1417     0.1197     261365      399180.0000  387125.4583  28.540      0.000      186.199        -160.4563  -48136.8775   89538.6341
44400.106    0.1372     0.1197     263556      399108.0000  388109.2417  28.487      0.000      186.777        -161.4549  -48436.4805   89538.6341
44700.010    0.1382     0.1197     265744      399472.0000  388575.8299  28.433      0.000      186.462        -159.3052  -47791.5702   89538.6341
45000.066    0.1316     0.1197     267936      399112.0000  387526.6311  28.380      0.000      186.896        -154.9085  -46472.5580   89538.6341
45300.051    0.1352     0.1197     270122      398808.0000  386359.7570  28.180      0.000      186.346        -155.3488  -46604.6495   89538.6341
45600.053    0.1329     0.1197     272313      399216.0000  389299.2907  27.980      0.000      185.377        -166.9120  -50073.5914   89538.6341
45900.023    0.1332     0.1197     274501      399884.0000  390106.6418  27.780      0.000      187.832        -161.3493  -48404.7921   89538.6341
46200.054    0.1416     0.1197     276694      400152.0000  391514.5711  27.580      0.000      188.265        -164.9622  -49488.6469   89538.6341
46500.088    0.1408     0.1197     278884      399860.0000  390777.3152  27.380      0.000      188.637        -158.0733  -47422.0005   89538.6341
46800.119    0.1396     0.1197     281076      400164.0000  391564.1378  27.180      0.000      187.860        -163.6554  -49096.6139   89538.6341
47100.117    0.1377     0.1197     283266      400084.0000  391523.7590  26.910      0.000      188.377        -161.7216  -48516.4888   89538.6341
47400.104    0.1373     0.1197     285453      399536.0000  389555.5025  26.640      0.000      187.193        -154.7952  -46438.5511   89538.6341
47700.061    0.1399     0.1197     287640      399384.0000  389377.3258  26.370      0.000      185.216        -158.0415  -47412.4603   89538.6341
48000.095    0.1337     0.1197     289828      399744.0000  389650.9567  26.100      0.000      186.158        -160.2000  -48059.9969   89538.6341
48300.013    0.1363     0.1197     292015      399572.0000  388708.5353  25.830      0.000      184.728        -156.2419  -46872.5631   89538.6341
48600.020    0.1380     0.1197     294206      400900.0000  391450.6268  25.560      0.000      184.115        -167.8904  -50367.1230   89538.6341
48900.050    0.1381     0.1197     296396      402024.0000  390930.9269  25.263      0.000      185.697        -157.4421  -47232.6377   89538.6341
49200.067    0.1391     0.1197     298584      402576.0000  390114.2206  24.967      0.000      184.791        -157.9623  -47388.6782   89538.6341
49500.020    0.1353     0.1197     300773      403500.0000  390818.1231  24.670      0.000      184.740        -161.9575  -48587.2502   89538.6341
49800.123    0.1389     0.1197     302962      403732.0000  391050.3575  24.373      0.000      184.418        -160.5852  -48175.5504   89538.6341
50100.021    0.1407     0.1197     305148      404012.0000  390172.2491  24.077      0.000      184.968        -157.0311  -47109.3229   89538.6341
50400.088    0.1354     0.1197     307337      404252.0000  389962.0169  23.780      0.000      184.175        -159.8512  -47955.3640   89538.6341
50700.068    0.1404     0.1197     309525      403904.0000  390592.4350  23.493      0.000      182.616        -161.5278  -48458.3456   89538.6341
51000.026    0.1355     0.1197     311714      404296.0000  390567.3426  23.207      0.000      183.186        -158.5722  -47571.6493   89538.6341
51300.085    0.1374     0.1197     313899      404128.0000  387919.7285  22.920      0.000      183.379        -151.6225  -45486.7393   89538.6341
51600.045    0.1326     0.1197     316084      403940.0000  387911.6573  22.633      0.000      179.101        -158.6244  -47587.3233   89538.6341
51900.062    0.1374     0.1197     318271      404100.0000  389319.5057  22.347      0.000      179.719        -160.6388  -48191.6488   89538.6341
52200.000    0.1343     0.1197     320454      404028.0000  387447.7703  22.060      0.000      180.206        -151.3440  -45403.2090   89538.6341
52500.065    0.1381     0.1197     322642      404456.0000  389296.6207  21.797      0.000      177.758        -163.1290  -48938.6938   89538.6341
52800.085    0.1357     0.1197     324830      405024.0000  389852.4752  21.533      0.000      180.557        -159.3029  -47790.8796   89538.6341
53100.047    0.1342     0.1197     327018      405148.0000  391219.0511  21.270      0.000      180.273        -164.2390  -49271.7019   89538.6341
53400.057    0.1388     0.1197     329207      405780.0000  391880.2633  21.007      0.000      181.717        -161.7561  -48526.8188   89538.6341
53700.115    0.1386     0.1197     331396      405708.0000  391730.8115  20.743      0.000      182.215        -161.1917  -48357.5207   89538.6341
54000.037    0.1408     0.1197     333579      405104.0000  388394.3720  20.480      0.000      180.876        -149.0262  -44707.8554   89538.6341
54300.000    0.1337     0.1197     335762      404832.0000  388184.9204  20.240      0.000      177.385        -158.3638  -47509.1347   89538.6341
54600.044    0.1364     0.1197     337948      405512.0000  389063.6694  20.000      0.000      177.890        -159.7700  -47930.9915   89538.6341
54900.027    0.1327     0.1197     340135      405872.0000  390518.9497  19.760      0.000      177.405        -162.2998  -48689.9480   89538.6341
55200.081    0.1338     0.1197     342327      406952.0000  393584.8264  19.520      0.000      178.181        -167.1510  -50145.3047   89538.6341
55500.101    0.1313     0.1197     344514      407104.0000  393133.7566  19.280      0.000      182.062        -160.0524  -48015.7138   89538.6341
55800.107    0.1366     0.1197     346702      406884.0000  390844.6472  19.040      0.000      179.840        -154.8634  -46459.0162   89538.6341
56100.041    0.1410     0.1197     348887      406996.0000  391182.7623  18.827      0.000      179.014        -161.9521  -48585.6434   89538.6341
56400.130    0.1397     0.1197     351075      407420.0000  392015.6024  18.613      0.000      177.639        -161.4047  -48421.3964   89538.6341
56700.064    0.1371     0.1197     353262      407824.0000  392988.0610  18.400      0.000      179.617        -163.3274  -48998.2249   89538.6341
57000.039    0.1383     0.1197     355451      408332.0000  393688.7725  18.187      0.000      178.125        -162.3603  -48708.0920   89538.6341
57300.115    0.1361     0.1189     357640      408556.0000  391901.7057  17.973      0.000      178.720        -154.6337  -46390.0955   89538.6341
57600.060    0.1350     0.1189     359822      407792.0000  388909.9933  17.760      0.000      175.701        -150.2673  -45080.2042   89538.6341
57900.120    0.1384     0.1189     362007      407780.0000  388924.1562  17.567      0.000      174.508        -158.4874  -47546.2231   89538.6341
58200.063    0.1369     0.1189     364190      408244.0000  391032.5311  17.373      0.000      174.364        -164.0382  -49211.4654   89538.6341
58500.122    0.1437     0.1189     366374      408420.0000  391937.9741  17.180      0.000      175.482        -160.3926  -48117.7923   89538.6341
58800.061    0.1373     0.1189     368559      408580.0000  391109.9372  16.987      0.000      175.774        -155.5642  -46669.2562   89538.6341
59100.114    0.1316     0.1189     370744      408528.0000  390043.1220  16.793      0.000      175.918        -156.1194  -46835.8274   89538.6341
59400.122    0.1369     0.1189     372927      408400.0000  390674.5741  16.600      0.000      174.160        -161.0863  -48325.8973   89538.6341
59700.052    0.1375     0.1189     375114      408940.0000  391641.7438  16.430      0.000      174.212        -161.3684  -48410.5335   89538.6341
60000.045    0.1371     0.1189     377298      408588.0000  389683.8059  16.260      0.000      177.061        -152.9233  -45876.9955   89538.6341
60300.056    0.1372     0.1189     379483      408900.0000  391388.8071  16.090      0.000      172.381        -163.3594  -49007.8122   89538.6341
60600.014    0.1393     0.1189     381670      409732.0000  393135.0639  15.920      0.000      174.290        -162.7412  -48822.3493   89538.6341
60900.038    0.1377     0.1189     383855      409612.0000  392357.8616  15.750      0.000      176.167        -157.7714  -47331.4060   89538.6341
61200.121    0.1432     0.1189     386041      409684.0000  392112.8556  15.580      0.000      173.936        -159.0998  -47729.9284   89538.6341
61500.087    0.1352     0.1189     388222      409824.0000  392166.8801  15.430      0.000      174.433        -158.6067  -47582.0085   89538.6341
61800.084    0.1325     0.1189     390408      410116.0000  393113.0869  15.280      0.000      174.115        -162.4099  -48722.9694   89538.6341
62100.003    0.1406     0.1189     392593      410444.0000  392874.2170  15.130      0.000      174.719        -157.4681  -47240.4373   89538.6341
62400.075    0.1395     0.1189     394782      410876.0000  395713.0945  14.980      0.000      173.584        -168.8887  -50666.6010   89538.6341
62700.023    0.1380     0.1189     396970      411064.0000  394932.3712  14.830      0.000      174.751        -156.8260  -47047.8102   89538.6341
63000.062    0.1384     0.1189     399154      410496.0000  392075.7028  14.680      0.000      174.679        -151.5513  -45465.4013   89538.6341
63300.035    0.1408     0.1189     401337      410276.0000  390937.4174  14.540      0.000      173.068        -155.0698  -46520.9365   89538.6341
63600.015    0.1326     0.1189     403521      410760.0000  392321.8878  14.400      0.000      170.755        -161.7121  -48513.6368   89538.6341
63900.030    0.1326     0.1189     405707      411436.0000  394575.3145  14.260      0.000      171.991        -164.8850  -49465.5000   89538.6341
64200.024    0.1374     0.1189     407894      411900.0000  394810.0520  14.120      0.000      172.999        -158.4244  -47527.3329   89538.6341
64500.031    0.1378     0.1189     410080      412304.0000  394371.0188  13.980      0.000      173.266        -158.2115  -47463.4492   89538.6341
64800.063    0.1409     0.1189     412266      412296.0000  394602.7126  13.840      0.000      173.713        -159.9151  -47974.5397   89538.6341
```

## tail $LF_WORK/run_aug2021_proto_fg_W1_2m_barec_r16/results/res.mass

```
$ tail -n 400 /home/mgeldokla/scratch/lisflood/run_aug2021_proto_fg_W1_2m_barec_r16/results/res.mass
Time         Tstep      MinTstep   NumTsteps    Area         Vol         Qin         Hds        Qout          Qerror       Verror       Rain-(Inf+Evap)
0.873        0.8734     1.0000     1            65360.0000   15575.5520  4.360       0.000      9.102            -0.1908     -57.2300       0.0000
300.229      0.3294     0.2856     876         107680.0000   16980.0670  3.824       0.000      3.179            -4.2616   -1278.4661       0.0000
600.309      0.3709     0.2856     1736        104652.0000   17801.6688  3.287       0.000      3.819            -2.6205    -786.1538       0.0000
900.309      0.3662     0.2856     2568        101856.0000   18137.9991  2.750       0.000      4.501            -2.4713    -741.3955       0.0000
1200.089     0.3808     0.2856     3392         96860.0000   18222.4378  2.214       0.000      4.903            -3.2366    -970.9798       0.0000
1500.082     0.3680     0.2856     4204         92400.0000   18476.0076  1.677       0.000      4.068            -3.5137   -1054.1095       0.0000
1800.312     0.3626     0.2856     5025         90240.0000   18887.4808  1.140       0.000      4.297            -3.9986   -1199.5796       0.0000
2100.264     0.3558     0.2856     5872         86916.0000   19359.6348  1.097       0.000      4.783            -4.9230   -1476.8996       0.0000
2400.188     0.3290     0.2856     6740         83340.0000   19756.9608  1.053       0.000      4.998            -5.1910   -1557.3107       0.0000
2700.244     0.3285     0.2856     7633         79764.0000   20415.2948  1.010       0.000      5.869            -6.5167   -1955.0012       0.0000
3000.194     0.3274     0.2856     8541         78268.0000   20658.7368  0.967       0.000      6.196            -6.0159   -1804.7672       0.0000
3300.255     0.3300     0.2856     9461         76852.0000   21067.1843  0.923       0.000      6.662            -6.7563   -2026.8854       0.0000
3600.031     0.3288     0.2856     10391        75828.0000   21490.8301  0.880       0.000      6.784            -7.1037   -2131.1227       0.0000
3900.112     0.3226     0.2856     11335        74176.0000   21788.0625  0.880       0.000      6.857            -7.0113   -2103.3771       0.0000
4200.277     0.3010     0.2845     12293        72884.0000   22347.7774  0.880       0.000      7.310            -7.9173   -2375.1883       0.0000
4500.076     0.3180     0.2845     13250        71508.0000   22540.7080  0.880       0.000      7.167            -7.0533   -2116.0035       0.0000
4800.205     0.2996     0.2736     14212        70440.0000   22905.3610  0.880       0.000      7.412            -7.4972   -2249.1642       0.0000
5100.177     0.3128     0.2736     15181        69256.0000   23325.9638  0.880       0.000      7.645            -7.9852   -2395.5484       0.0000
5400.113     0.3050     0.2682     16154        68060.0000   23656.8947  0.880       0.000      7.787            -7.9778   -2393.3303       0.0000
5700.197     0.3071     0.2682     17128        67688.0000   23797.5918  0.887       0.000      6.876            -7.2048   -2161.4481       0.0000
6000.181     0.3042     0.2682     18112        67948.0000   24515.4183  0.893       0.000      7.935            -9.1916   -2757.4885       0.0000
6300.217     0.3037     0.2682     19105        68204.0000   24804.4499  0.900       0.000      8.349            -8.3274   -2498.2277       0.0000
6600.156     0.2983     0.2682     20107        68420.0000   25235.7431  0.907       0.000      7.950            -8.8866   -2665.9664       0.0000
6900.201     0.2907     0.2682     21112        68848.0000   25702.8967  0.913       0.000      8.751            -9.1211   -2736.3262       0.0000
7200.122     0.2982     0.2657     22128        69760.0000   26149.6909  0.920       0.000      8.774            -9.6013   -2880.3989       0.0000
7500.024     0.2904     0.2657     23148        70076.0000   26399.1480  0.913       0.000      8.706            -8.8676   -2660.2831      25.7793
7800.129     0.3007     0.2657     24167        71124.0000   26727.6281  0.907       0.000      8.859            -9.0210   -2706.2903      51.5760
8100.235     0.2891     0.2657     25186        71336.0000   27205.4326  0.900       0.000      9.449            -9.9280   -2978.3952      77.3728
8400.073     0.2741     0.2617     26214        71004.0000   28900.9432  0.893       0.000      9.823           -14.2269   -4268.0629     103.1466
8700.154     0.2414     0.2404     27337        70372.0000   32484.3446  0.887       0.000      9.072           -20.5924   -6177.7208     128.9412
9000.185     0.2446     0.2248     28546        70756.0000   35398.6107  0.880       0.000      7.551           -16.9896   -5096.8671     154.7316
9300.045     0.2330     0.2059     29814        71740.0000   39528.2942  0.867       0.000      7.447           -20.1033   -6030.9929     180.5072
9600.206     0.2359     0.2055     31116        72808.0000   43287.3625  0.853       0.000      9.982           -20.0781   -6023.4214     206.3087
9900.184     0.2198     0.2055     32440        73988.0000   46331.1964  0.840       0.000      13.008          -20.8350   -6250.5100     232.0945
10200.205    0.2266     0.2015     33776        75228.0000   49017.5309  0.827       0.000      15.426          -22.4156   -6724.6707     257.8840
10500.084    0.2176     0.1982     35139        78204.0000   53375.4319  0.813       0.000      18.968          -30.7104   -9213.1246     283.6613
10800.030    0.2202     0.1906     36543        82916.0000   57980.3009  0.800       0.000      21.391          -34.4481  -10334.4292     309.4444
11100.151    0.2171     0.1906     37974        90860.0000   61946.6828  0.790       0.000      23.551          -34.7534  -10426.0167     348.0098
11400.168    0.2137     0.1865     39415        96632.0000   65965.6489  0.780       0.000      24.137          -36.3884  -10916.5268     386.5621
11700.131    0.2054     0.1818     40866       100380.0000   69816.3482  0.770       0.000      25.010          -36.3975  -10919.2382     425.1074
12000.122    0.2071     0.1789     42324       103524.0000   73499.5594  0.760       0.000      27.928          -37.9763  -11392.8850     463.6562
12300.047    0.2050     0.1789     43784       105968.0000   75722.4061  0.750       0.000      30.999          -36.2442  -10873.2561     502.1966
12600.027    0.2017     0.1789     45250       107816.0000   77470.3021  0.740       0.000      33.191          -37.2523  -11175.6846     540.7440
12900.088    0.2069     0.1789     46729       109372.0000   79660.6944  0.733       0.000      35.026          -40.6736  -12202.0936     579.3019
13200.043    0.1993     0.1789     48235       112068.0000   84959.4949  0.727       0.000      36.587          -52.3602  -15708.0529     617.8461
13500.120    0.1969     0.1780     49769       116584.0000   89774.9942  0.720       0.000      42.030          -54.2086  -16262.5792     656.4060
13800.101    0.1955     0.1773     51312       119484.0000   92884.6104  0.713       0.000      47.377          -54.1164  -16234.9178     694.9536
14100.185    0.1995     0.1709     52869       122308.0000   95442.3823  0.707       0.000      50.476          -56.7651  -17029.5417     733.5144
14400.048    0.1987     0.1665     54438       125080.0000   98299.3635  0.700       0.000      52.394          -60.1155  -18034.6351     772.0469
14700.162    0.1906     0.1665     56018       147460.0000  103113.7118  0.783       0.000      56.752          -61.6075  -18482.2406    3283.2817
15000.072    0.1896     0.1665     57599       160412.0000  105975.8544  0.867       0.000      59.887          -58.7657  -17629.7156    5792.8028
15300.097    0.1899     0.1665     59181       176720.0000  109319.3877  0.950       0.000      59.773          -62.0927  -18627.8242    8303.2917
15600.012    0.1890     0.1665     60765       212736.0000  111440.6424  1.033       0.000      60.863          -59.3676  -17810.2676   10812.8545
15900.170    0.1852     0.1665     62358       258704.0000  113727.7765  1.117       0.000      60.889          -59.0059  -17701.7707   13324.4535
16200.041    0.1888     0.1665     63953       302044.0000  116424.0168  1.200       0.000      61.158          -60.7723  -18231.6825   15833.6538
16500.067    0.1800     0.1665     65552       340180.0000  119348.2404  1.393       0.000      62.697          -62.4639  -18739.1698   18344.1515
16800.039    0.1864     0.1665     67145       370832.0000  120676.0680  1.587       0.000      63.255          -57.8887  -17366.5968   20854.1946
17100.149    0.1919     0.1665     68742       396944.0000  122801.7616  1.780       0.000      63.861          -60.7397  -18221.8966   23365.3946
17400.070    0.1890     0.1665     70347       420128.0000  125992.8453  1.973       0.000      65.583          -65.6475  -19694.2609   25875.0099
17700.019    0.1933     0.1614     71951       440908.0000  129146.6272  2.167       0.000      68.340          -67.1269  -20138.0681   28384.8551
18000.134    0.1800     0.1614     73567       459264.0000  130571.6500  2.360       0.000      69.119          -63.4046  -19021.3914   30896.0993
18300.083    0.1870     0.1614     75175       512736.0000  136991.9083  2.687       0.000      68.918          -71.7276  -21518.2717   35782.2290
18600.021    0.1850     0.1614     76813       581268.0000  155000.8798  3.013       0.000      71.348         -110.5266  -33157.9748   40668.1833
18900.123    0.1522     0.1424     78584       647228.0000  174784.1747  3.340       0.000      78.012         -122.9427  -36882.8220   45556.7997
19200.037    0.1522     0.1380     80518       715720.0000  200253.5126  3.667       0.000      77.557         -140.7253  -42217.5849   50442.3640
19500.028    0.1494     0.1349     82542       775108.0000  220012.8264  3.993       0.000      71.217         -124.8286  -37448.5894   55329.1751
19800.083    0.1414     0.1289     84613       823764.0000  247796.1730  4.320       0.000      66.599         -139.7183  -41915.5048   60217.0277
20100.137    0.1421     0.1289     86725       863164.0000  278154.3021  4.813       0.000      77.583         -151.2394  -45371.8060   65104.8710
20400.100    0.1401     0.1276     88857       894860.0000  305381.7903  5.307       0.000      101.835        -158.6571  -47597.1172   69991.2356
20700.061    0.1372     0.1276     91000       920576.0000  322436.1193  5.800       0.000      122.389        -147.4722  -44241.6501   74877.5518
21000.041    0.1342     0.1262     93163       943496.0000  339447.8643  6.293       0.000      133.806        -163.4076  -49022.2679   79764.1835
21300.125    0.1387     0.1238     95340       962512.0000  351563.4345  6.787       0.000      147.475        -157.6918  -47307.5460   84652.5165
21600.073    0.1373     0.1238     97518       977404.0000  361057.4033  7.280       0.000      159.146        -162.8823  -48864.6858   89538.6341
21900.107    0.1402     0.1238     99701       906428.0000  360702.5644  7.617       0.000      163.667        -151.5541  -45466.2409   89538.6341
22200.012    0.1417     0.1238     101882      839320.0000  359977.7991  7.953       0.000      165.908        -155.8869  -46766.0637   89538.6341
22500.057    0.1388     0.1214     104064      786120.0000  358429.5622  8.290       0.000      164.674        -152.9374  -45881.2305   89538.6341
22800.080    0.1402     0.1214     106247      742528.0000  359415.9160  8.627       0.000      166.644        -160.8234  -48247.0072   89538.6341
23100.124    0.1403     0.1214     108431      704744.0000  360294.2439  8.963       0.000      167.397        -160.6544  -48196.3305   89538.6341
23400.053    0.1369     0.1214     110614      671724.0000  359660.5650  9.300       0.000      167.880        -155.7729  -46731.8619   89538.6341
23700.035    0.1373     0.1214     112796      643252.0000  359890.5211  9.443       0.000      167.489        -160.3680  -48110.3986   89538.6341
24000.016    0.1392     0.1214     114981      620132.0000  361587.0582  9.587       0.000      167.103        -163.3620  -49008.5900   89538.6341
24300.081    0.1380     0.1214     117166      598888.0000  360589.6590  9.730       0.000      170.590        -156.5737  -46972.1186   89538.6341
24600.088    0.1322     0.1214     119350      580252.0000  361577.2645  9.873       0.000      168.894        -163.3179  -48995.3679   89538.6341
24900.050    0.1410     0.1214     121541      565184.0000  362555.7982  10.017      0.000      170.009        -161.8703  -48561.0797   89538.6341
25200.121    0.1372     0.1214     123724      550384.0000  360810.3962  10.160      0.000      171.809        -156.2727  -46881.8188   89538.6341
25500.119    0.1393     0.1214     125910      537396.0000  361118.1549  10.430      0.000      169.475        -161.0704  -48321.1168   89538.6341
25800.038    0.1341     0.1209     128094      525656.0000  360810.4649  10.700      0.000      170.219        -158.0504  -47415.1317   89538.6341
26100.050    0.1405     0.1202     130283      515648.0000  361581.9090  10.970      0.000      168.632        -161.8030  -48540.8999   89538.6341
26400.113    0.1408     0.1202     132463      506180.0000  359168.3664  11.240      0.000      172.244        -150.6246  -45187.3657   89538.6341
26700.062    0.1363     0.1202     134641      497928.0000  358090.1934  11.510      0.000      166.934        -154.1829  -46254.8560   89538.6341
27000.075    0.1354     0.1202     136821      490616.0000  358295.5010  11.780      0.000      166.002        -155.4090  -46622.7062   89538.6341
27300.051    0.1401     0.1202     139004      484260.0000  359840.0660  12.093      0.000      167.021        -159.0991  -47729.7335   89538.6341
27600.034    0.1396     0.1202     141189      478436.0000  362671.8029  12.407      0.000      166.720        -163.9354  -49180.6064   89538.6341
27900.070    0.1368     0.1202     143374      473068.0000  363276.6002  12.720      0.000      169.904        -157.6712  -47301.3480   89538.6341
28200.050    0.1396     0.1202     145558      468860.0000  364677.6739  13.033      0.000      169.836        -160.9705  -48291.1497   89538.6341
28500.095    0.1396     0.1202     147743      464428.0000  364183.2434  13.347      0.000      172.714        -156.3625  -46908.7618   89538.6341
28800.098    0.1367     0.1202     149929      460324.0000  364570.4137  13.660      0.000      171.418        -160.0562  -48016.8533   89538.6341
29100.052    0.1394     0.1202     152112      456420.0000  364695.4995  13.833      0.000      171.153        -158.6688  -47600.6527   89538.6341
29400.057    0.1354     0.1202     154299      453120.0000  366657.4688  14.007      0.000      171.207        -163.8148  -49144.4474   89538.6341
29700.127    0.1383     0.1202     156485      449268.0000  365471.8669  14.180      0.000      173.739        -153.4304  -46029.1167   89538.6341
30000.076    0.1382     0.1202     158666      445696.0000  364157.2951  14.353      0.000      171.212        -154.0042  -46201.2665   89538.6341
30300.062    0.1400     0.1202     160845      441716.0000  362079.4825  14.527      0.000      170.554        -149.9187  -44975.6075   89538.6341
30600.009    0.1403     0.1202     163023      438584.0000  363119.9764  14.700      0.000      168.538        -158.8961  -47668.8306   89538.6341
30900.014    0.1408     0.1202     165208      436480.0000  366745.8023  14.833      0.000      169.565        -165.8397  -49751.9001   89538.6341
31200.130    0.1421     0.1197     167391      434264.0000  368417.9252  14.967      0.000      171.033        -160.6251  -48187.5161   89538.6341
31500.132    0.1376     0.1197     169578      431828.0000  370096.6086  15.100      0.000      172.515        -162.7963  -48838.8921   89538.6341
31800.039    0.1377     0.1197     171761      429440.0000  368838.5493  15.233      0.000      173.966        -154.5404  -46362.1134   89538.6341
32100.041    0.1412     0.1197     173946      426808.0000  367500.9395  15.367      0.000      171.425        -153.0149  -45904.4626   89538.6341
32400.002    0.1412     0.1197     176131      424868.0000  367430.8618  15.500      0.000      172.063        -157.1188  -47135.6330   89538.6341
32700.008    0.1425     0.1197     178312      422808.0000  368518.0274  15.660      0.000      172.232        -160.3908  -48117.2476   89538.6341
33000.095    0.1432     0.1197     180498      421464.0000  369778.3274  15.820      0.000      171.542        -159.4714  -47841.4111   89538.6341
33300.137    0.1397     0.1197     182684      419344.0000  370717.0384  15.980      0.000      174.113        -160.5976  -48179.2843   89538.6341
33600.073    0.1361     0.1197     184873      418028.0000  372092.8239  16.140      0.000      172.696        -161.2933  -48388.0017   89538.6341
33900.036    0.1400     0.1197     187056      416224.0000  370871.0466  16.300      0.000      174.472        -153.7100  -46112.9890   89538.6341
34200.026    0.1379     0.1197     189239      414248.0000  370498.8619  16.460      0.000      173.832        -156.5642  -46969.2524   89538.6341
34500.046    0.1421     0.1197     191423      412804.0000  371067.0020  16.703      0.000      173.844        -158.4937  -47548.1054   89538.6341
34800.041    0.1373     0.1197     193609      411868.0000  374212.3510  16.947      0.000      173.554        -167.5183  -50255.4783   89538.6341
35100.083    0.1359     0.1197     195796      410984.0000  374363.7995  17.190      0.000      176.736        -159.0012  -47700.3546   89538.6341
35400.024    0.1411     0.1197     197981      409652.0000  373475.0879  17.433      0.000      177.097        -157.5880  -47276.3906   89538.6341
35700.128    0.1390     0.1197     200168      408720.0000  374425.2017  17.677      0.000      175.845        -162.3366  -48700.9767   89538.6341
36000.093    0.1387     0.1197     202352      406864.0000  372217.3196  17.920      0.000      177.532        -151.8053  -45541.5924   89538.6341
36300.094    0.1320     0.1197     204532      405672.0000  371330.1763  18.380      0.000      173.853        -153.8533  -46155.9889   89538.6341
36600.143    0.1434     0.1197     206716      405196.0000  373043.1285  18.840      0.000      175.309        -161.1313  -48339.3873   89538.6341
36900.126    0.1363     0.1197     208899      404564.0000  374036.1524  19.300      0.000      175.119        -159.4765  -47842.9605   89538.6341
37200.089    0.1361     0.1197     211086      404060.0000  374774.8441  19.760      0.000      176.794        -159.4848  -47845.4438   89538.6341
37500.108    0.1390     0.1197     213268      403324.0000  374111.0777  20.220      0.000      178.400        -155.0804  -46524.1273   89538.6341
37800.008    0.1452     0.1197     215451      402904.0000  375317.5529  20.680      0.000      175.069        -160.4101  -48123.0317   89538.6341
38100.093    0.1352     0.1197     217639      402788.0000  377062.3715  21.337      0.000      178.503        -161.4596  -48437.8880   89538.6341
38400.074    0.1412     0.1197     219820      401980.0000  375769.4146  21.993      0.000      180.482        -153.7568  -46127.0418   89538.6341
38700.072    0.1411     0.1197     222006      401544.0000  376467.3630  22.650      0.000      179.377        -159.7623  -47928.6815   89538.6341
39000.087    0.1375     0.1197     224189      401484.0000  376811.1402  23.307      0.000      179.970        -157.4253  -47227.5792   89538.6341
39300.093    0.1374     0.1197     226371      400940.0000  377509.2283  23.963      0.000      180.090        -158.6773  -47603.1949   89538.6341
39600.139    0.1415     0.1197     228557      401240.0000  379280.0539  24.620      0.000      179.861        -160.8755  -48262.6380   89538.6341
39900.057    0.1397     0.1197     230742      400796.0000  380474.1806  25.107      0.000      183.086        -160.8237  -48247.1054   89538.6341
40200.082    0.1398     0.1197     232931      400724.0000  381208.5795  25.593      0.000      181.045        -159.3302  -47799.0733   89538.6341
40500.118    0.1377     0.1197     235116      400516.0000  381183.0535  26.080      0.000      184.165        -157.2581  -47177.4182   89538.6341
40800.121    0.1377     0.1197     237302      400212.0000  380759.3882  26.567      0.000      183.072        -155.8962  -46768.8683   89538.6341
41100.086    0.1436     0.1197     239486      399900.0000  380100.9578  27.053      0.000      182.128        -154.7081  -46412.4275   89538.6341
41400.005    0.1390     0.1197     241673      399812.0000  381982.3329  27.540      0.000      181.773        -160.5646  -48169.3705   89538.6341
41700.074    0.1347     0.1197     243860      399944.0000  383672.9416  27.733      0.000      186.192        -161.6706  -48501.1946   89538.6341
42000.129    0.1395     0.1197     246049      400292.0000  385925.6076  27.927      0.000      186.707        -165.4090  -49622.7092   89538.6341
42300.018    0.1361     0.1197     248239      400096.0000  385849.1584  28.120      0.000      188.201        -158.7031  -47610.9243   89538.6341
42600.020    0.1394     0.1197     250426      399396.0000  385065.7038  28.313      0.000      187.281        -156.8316  -47049.4766   89538.6341
42900.109    0.1380     0.1197     252615      399516.0000  384783.9597  28.507      0.000      186.006        -156.5869  -46976.0607   89538.6341
43200.006    0.1357     0.1197     254799      399324.0000  384829.2255  28.700      0.000      185.799        -157.4161  -47224.8255   89538.6341
43500.006    0.1352     0.1197     256987      399112.0000  385241.8770  28.647      0.000      184.726        -158.4057  -47521.7157   89538.6341
43800.005    0.1369     0.1197     259173      399168.0000  386215.0411  28.593      0.000      185.774        -160.4314  -48129.4335   89538.6341
44100.060    0.1417     0.1197     261365      399180.0000  387125.4583  28.540      0.000      186.199        -160.4563  -48136.8775   89538.6341
44400.106    0.1372     0.1197     263556      399108.0000  388109.2417  28.487      0.000      186.777        -161.4549  -48436.4805   89538.6341
44700.010    0.1382     0.1197     265744      399472.0000  388575.8299  28.433      0.000      186.462        -159.3052  -47791.5702   89538.6341
45000.066    0.1316     0.1197     267936      399112.0000  387526.6311  28.380      0.000      186.896        -154.9085  -46472.5580   89538.6341
45300.051    0.1352     0.1197     270122      398808.0000  386359.7570  28.180      0.000      186.346        -155.3488  -46604.6495   89538.6341
45600.053    0.1329     0.1197     272313      399216.0000  389299.2907  27.980      0.000      185.377        -166.9120  -50073.5914   89538.6341
45900.023    0.1332     0.1197     274501      399884.0000  390106.6418  27.780      0.000      187.832        -161.3493  -48404.7921   89538.6341
46200.054    0.1416     0.1197     276694      400152.0000  391514.5711  27.580      0.000      188.265        -164.9622  -49488.6469   89538.6341
46500.088    0.1408     0.1197     278884      399860.0000  390777.3152  27.380      0.000      188.637        -158.0733  -47422.0005   89538.6341
46800.119    0.1396     0.1197     281076      400164.0000  391564.1378  27.180      0.000      187.860        -163.6554  -49096.6139   89538.6341
47100.117    0.1377     0.1197     283266      400084.0000  391523.7590  26.910      0.000      188.377        -161.7216  -48516.4888   89538.6341
47400.104    0.1373     0.1197     285453      399536.0000  389555.5025  26.640      0.000      187.193        -154.7952  -46438.5511   89538.6341
47700.061    0.1399     0.1197     287640      399384.0000  389377.3258  26.370      0.000      185.216        -158.0415  -47412.4603   89538.6341
48000.095    0.1337     0.1197     289828      399744.0000  389650.9567  26.100      0.000      186.158        -160.2000  -48059.9969   89538.6341
48300.013    0.1363     0.1197     292015      399572.0000  388708.5353  25.830      0.000      184.728        -156.2419  -46872.5631   89538.6341
48600.020    0.1380     0.1197     294206      400900.0000  391450.6268  25.560      0.000      184.115        -167.8904  -50367.1230   89538.6341
48900.050    0.1381     0.1197     296396      402024.0000  390930.9269  25.263      0.000      185.697        -157.4421  -47232.6377   89538.6341
49200.067    0.1391     0.1197     298584      402576.0000  390114.2206  24.967      0.000      184.791        -157.9623  -47388.6782   89538.6341
49500.020    0.1353     0.1197     300773      403500.0000  390818.1231  24.670      0.000      184.740        -161.9575  -48587.2502   89538.6341
49800.123    0.1389     0.1197     302962      403732.0000  391050.3575  24.373      0.000      184.418        -160.5852  -48175.5504   89538.6341
50100.021    0.1407     0.1197     305148      404012.0000  390172.2491  24.077      0.000      184.968        -157.0311  -47109.3229   89538.6341
50400.088    0.1354     0.1197     307337      404252.0000  389962.0169  23.780      0.000      184.175        -159.8512  -47955.3640   89538.6341
50700.068    0.1404     0.1197     309525      403904.0000  390592.4350  23.493      0.000      182.616        -161.5278  -48458.3456   89538.6341
51000.026    0.1355     0.1197     311714      404296.0000  390567.3426  23.207      0.000      183.186        -158.5722  -47571.6493   89538.6341
51300.085    0.1374     0.1197     313899      404128.0000  387919.7285  22.920      0.000      183.379        -151.6225  -45486.7393   89538.6341
51600.045    0.1326     0.1197     316084      403940.0000  387911.6573  22.633      0.000      179.101        -158.6244  -47587.3233   89538.6341
51900.062    0.1374     0.1197     318271      404100.0000  389319.5057  22.347      0.000      179.719        -160.6388  -48191.6488   89538.6341
52200.000    0.1343     0.1197     320454      404028.0000  387447.7703  22.060      0.000      180.206        -151.3440  -45403.2090   89538.6341
52500.065    0.1381     0.1197     322642      404456.0000  389296.6207  21.797      0.000      177.758        -163.1290  -48938.6938   89538.6341
52800.085    0.1357     0.1197     324830      405024.0000  389852.4752  21.533      0.000      180.557        -159.3029  -47790.8796   89538.6341
53100.047    0.1342     0.1197     327018      405148.0000  391219.0511  21.270      0.000      180.273        -164.2390  -49271.7019   89538.6341
53400.057    0.1388     0.1197     329207      405780.0000  391880.2633  21.007      0.000      181.717        -161.7561  -48526.8188   89538.6341
53700.115    0.1386     0.1197     331396      405708.0000  391730.8115  20.743      0.000      182.215        -161.1917  -48357.5207   89538.6341
54000.037    0.1408     0.1197     333579      405104.0000  388394.3720  20.480      0.000      180.876        -149.0262  -44707.8554   89538.6341
54300.000    0.1337     0.1197     335762      404832.0000  388184.9204  20.240      0.000      177.385        -158.3638  -47509.1347   89538.6341
54600.044    0.1364     0.1197     337948      405512.0000  389063.6694  20.000      0.000      177.890        -159.7700  -47930.9915   89538.6341
54900.027    0.1327     0.1197     340135      405872.0000  390518.9497  19.760      0.000      177.405        -162.2998  -48689.9480   89538.6341
55200.081    0.1338     0.1197     342327      406952.0000  393584.8264  19.520      0.000      178.181        -167.1510  -50145.3047   89538.6341
55500.101    0.1313     0.1197     344514      407104.0000  393133.7566  19.280      0.000      182.062        -160.0524  -48015.7138   89538.6341
55800.107    0.1366     0.1197     346702      406884.0000  390844.6472  19.040      0.000      179.840        -154.8634  -46459.0162   89538.6341
56100.041    0.1410     0.1197     348887      406996.0000  391182.7623  18.827      0.000      179.014        -161.9521  -48585.6434   89538.6341
56400.130    0.1397     0.1197     351075      407420.0000  392015.6024  18.613      0.000      177.639        -161.4047  -48421.3964   89538.6341
56700.064    0.1371     0.1197     353262      407824.0000  392988.0610  18.400      0.000      179.617        -163.3274  -48998.2249   89538.6341
57000.039    0.1383     0.1197     355451      408332.0000  393688.7725  18.187      0.000      178.125        -162.3603  -48708.0920   89538.6341
57300.115    0.1361     0.1189     357640      408556.0000  391901.7057  17.973      0.000      178.720        -154.6337  -46390.0955   89538.6341
57600.060    0.1350     0.1189     359822      407792.0000  388909.9933  17.760      0.000      175.701        -150.2673  -45080.2042   89538.6341
57900.120    0.1384     0.1189     362007      407780.0000  388924.1562  17.567      0.000      174.508        -158.4874  -47546.2231   89538.6341
58200.063    0.1369     0.1189     364190      408244.0000  391032.5311  17.373      0.000      174.364        -164.0382  -49211.4654   89538.6341
58500.122    0.1437     0.1189     366374      408420.0000  391937.9741  17.180      0.000      175.482        -160.3926  -48117.7923   89538.6341
58800.061    0.1373     0.1189     368559      408580.0000  391109.9372  16.987      0.000      175.774        -155.5642  -46669.2562   89538.6341
59100.114    0.1316     0.1189     370744      408528.0000  390043.1220  16.793      0.000      175.918        -156.1194  -46835.8274   89538.6341
59400.122    0.1369     0.1189     372927      408400.0000  390674.5741  16.600      0.000      174.160        -161.0863  -48325.8973   89538.6341
59700.052    0.1375     0.1189     375114      408940.0000  391641.7438  16.430      0.000      174.212        -161.3684  -48410.5335   89538.6341
60000.045    0.1371     0.1189     377298      408588.0000  389683.8059  16.260      0.000      177.061        -152.9233  -45876.9955   89538.6341
60300.056    0.1372     0.1189     379483      408900.0000  391388.8071  16.090      0.000      172.381        -163.3594  -49007.8122   89538.6341
60600.014    0.1393     0.1189     381670      409732.0000  393135.0639  15.920      0.000      174.290        -162.7412  -48822.3493   89538.6341
60900.038    0.1377     0.1189     383855      409612.0000  392357.8616  15.750      0.000      176.167        -157.7714  -47331.4060   89538.6341
61200.121    0.1432     0.1189     386041      409684.0000  392112.8556  15.580      0.000      173.936        -159.0998  -47729.9284   89538.6341
61500.087    0.1352     0.1189     388222      409824.0000  392166.8801  15.430      0.000      174.433        -158.6067  -47582.0085   89538.6341
61800.084    0.1325     0.1189     390408      410116.0000  393113.0869  15.280      0.000      174.115        -162.4099  -48722.9694   89538.6341
62100.003    0.1406     0.1189     392593      410444.0000  392874.2170  15.130      0.000      174.719        -157.4681  -47240.4373   89538.6341
62400.075    0.1395     0.1189     394782      410876.0000  395713.0945  14.980      0.000      173.584        -168.8887  -50666.6010   89538.6341
62700.023    0.1380     0.1189     396970      411064.0000  394932.3712  14.830      0.000      174.751        -156.8260  -47047.8102   89538.6341
63000.062    0.1384     0.1189     399154      410496.0000  392075.7028  14.680      0.000      174.679        -151.5513  -45465.4013   89538.6341
63300.035    0.1408     0.1189     401337      410276.0000  390937.4174  14.540      0.000      173.068        -155.0698  -46520.9365   89538.6341
63600.015    0.1326     0.1189     403521      410760.0000  392321.8878  14.400      0.000      170.755        -161.7121  -48513.6368   89538.6341
63900.030    0.1326     0.1189     405707      411436.0000  394575.3145  14.260      0.000      171.991        -164.8850  -49465.5000   89538.6341
64200.024    0.1374     0.1189     407894      411900.0000  394810.0520  14.120      0.000      172.999        -158.4244  -47527.3329   89538.6341
64500.031    0.1378     0.1189     410080      412304.0000  394371.0188  13.980      0.000      173.266        -158.2115  -47463.4492   89538.6341
64800.063    0.1409     0.1189     412266      412296.0000  394602.7126  13.840      0.000      173.713        -159.9151  -47974.5397   89538.6341
```

## tail $LF_WORK/run_aug2021_proto_fg_W1_2m_barec_t4/results/res.mass

```
$ tail -n 400 /home/mgeldokla/scratch/lisflood/run_aug2021_proto_fg_W1_2m_barec_t4/results/res.mass
Time         Tstep      MinTstep   NumTsteps    Area         Vol         Qin         Hds        Qout          Qerror       Verror       Rain-(Inf+Evap)
0.873        0.8734     1.0000     1            65360.0000   15575.5520  4.360       0.000      9.102            -0.1908     -57.2300       0.0000
300.229      0.3294     0.2856     876         107680.0000   16980.0670  3.824       0.000      3.179            -4.2616   -1278.4661       0.0000
600.309      0.3709     0.2856     1736        104652.0000   17801.6688  3.287       0.000      3.819            -2.6205    -786.1538       0.0000
900.309      0.3662     0.2856     2568        101856.0000   18137.9991  2.750       0.000      4.501            -2.4713    -741.3955       0.0000
1200.089     0.3808     0.2856     3392         96860.0000   18222.4378  2.214       0.000      4.903            -3.2366    -970.9798       0.0000
1500.082     0.3680     0.2856     4204         92400.0000   18476.0076  1.677       0.000      4.068            -3.5137   -1054.1095       0.0000
1800.312     0.3626     0.2856     5025         90240.0000   18887.4808  1.140       0.000      4.297            -3.9986   -1199.5796       0.0000
2100.264     0.3558     0.2856     5872         86916.0000   19359.6348  1.097       0.000      4.783            -4.9230   -1476.8996       0.0000
2400.188     0.3290     0.2856     6740         83340.0000   19756.9608  1.053       0.000      4.998            -5.1910   -1557.3107       0.0000
2700.244     0.3285     0.2856     7633         79764.0000   20415.2948  1.010       0.000      5.869            -6.5167   -1955.0012       0.0000
3000.194     0.3274     0.2856     8541         78268.0000   20658.7368  0.967       0.000      6.196            -6.0159   -1804.7672       0.0000
3300.255     0.3300     0.2856     9461         76852.0000   21067.1843  0.923       0.000      6.662            -6.7563   -2026.8854       0.0000
3600.031     0.3288     0.2856     10391        75828.0000   21490.8301  0.880       0.000      6.784            -7.1037   -2131.1227       0.0000
3900.112     0.3226     0.2856     11335        74176.0000   21788.0625  0.880       0.000      6.857            -7.0113   -2103.3771       0.0000
4200.277     0.3010     0.2845     12293        72884.0000   22347.7774  0.880       0.000      7.310            -7.9173   -2375.1883       0.0000
4500.076     0.3180     0.2845     13250        71508.0000   22540.7080  0.880       0.000      7.167            -7.0533   -2116.0035       0.0000
4800.205     0.2996     0.2736     14212        70440.0000   22905.3610  0.880       0.000      7.412            -7.4972   -2249.1642       0.0000
5100.177     0.3128     0.2736     15181        69256.0000   23325.9638  0.880       0.000      7.645            -7.9852   -2395.5484       0.0000
5400.113     0.3050     0.2682     16154        68060.0000   23656.8947  0.880       0.000      7.787            -7.9778   -2393.3303       0.0000
5700.197     0.3071     0.2682     17128        67688.0000   23797.5918  0.887       0.000      6.876            -7.2048   -2161.4481       0.0000
6000.181     0.3042     0.2682     18112        67948.0000   24515.4183  0.893       0.000      7.935            -9.1916   -2757.4885       0.0000
6300.217     0.3037     0.2682     19105        68204.0000   24804.4499  0.900       0.000      8.349            -8.3274   -2498.2277       0.0000
6600.156     0.2983     0.2682     20107        68420.0000   25235.7431  0.907       0.000      7.950            -8.8866   -2665.9664       0.0000
6900.201     0.2907     0.2682     21112        68848.0000   25702.8967  0.913       0.000      8.751            -9.1211   -2736.3262       0.0000
7200.122     0.2982     0.2657     22128        69760.0000   26149.6909  0.920       0.000      8.774            -9.6013   -2880.3989       0.0000
7500.024     0.2904     0.2657     23148        70076.0000   26399.1480  0.913       0.000      8.706            -8.8676   -2660.2831      25.7793
7800.129     0.3007     0.2657     24167        71124.0000   26727.6281  0.907       0.000      8.859            -9.0210   -2706.2903      51.5760
8100.235     0.2891     0.2657     25186        71336.0000   27205.4326  0.900       0.000      9.449            -9.9280   -2978.3952      77.3728
8400.073     0.2741     0.2617     26214        71004.0000   28900.9432  0.893       0.000      9.823           -14.2269   -4268.0629     103.1466
8700.154     0.2414     0.2404     27337        70372.0000   32484.3446  0.887       0.000      9.072           -20.5924   -6177.7208     128.9412
9000.185     0.2446     0.2248     28546        70756.0000   35398.6107  0.880       0.000      7.551           -16.9896   -5096.8671     154.7316
9300.045     0.2330     0.2059     29814        71740.0000   39528.2942  0.867       0.000      7.447           -20.1033   -6030.9929     180.5072
9600.206     0.2359     0.2055     31116        72808.0000   43287.3625  0.853       0.000      9.982           -20.0781   -6023.4214     206.3087
9900.184     0.2198     0.2055     32440        73988.0000   46331.1964  0.840       0.000      13.008          -20.8350   -6250.5100     232.0945
10200.205    0.2266     0.2015     33776        75228.0000   49017.5309  0.827       0.000      15.426          -22.4156   -6724.6707     257.8840
10500.084    0.2176     0.1982     35139        78204.0000   53375.4319  0.813       0.000      18.968          -30.7104   -9213.1246     283.6613
10800.030    0.2202     0.1906     36543        82916.0000   57980.3009  0.800       0.000      21.391          -34.4481  -10334.4292     309.4444
11100.151    0.2171     0.1906     37974        90860.0000   61946.6828  0.790       0.000      23.551          -34.7534  -10426.0167     348.0098
11400.168    0.2137     0.1865     39415        96632.0000   65965.6489  0.780       0.000      24.137          -36.3884  -10916.5268     386.5621
11700.131    0.2054     0.1818     40866       100380.0000   69816.3482  0.770       0.000      25.010          -36.3975  -10919.2382     425.1074
12000.122    0.2071     0.1789     42324       103524.0000   73499.5594  0.760       0.000      27.928          -37.9763  -11392.8850     463.6562
12300.047    0.2050     0.1789     43784       105968.0000   75722.4061  0.750       0.000      30.999          -36.2442  -10873.2561     502.1966
12600.027    0.2017     0.1789     45250       107816.0000   77470.3021  0.740       0.000      33.191          -37.2523  -11175.6846     540.7440
12900.088    0.2069     0.1789     46729       109372.0000   79660.6944  0.733       0.000      35.026          -40.6736  -12202.0936     579.3019
13200.043    0.1993     0.1789     48235       112068.0000   84959.4949  0.727       0.000      36.587          -52.3602  -15708.0529     617.8461
13500.120    0.1969     0.1780     49769       116584.0000   89774.9942  0.720       0.000      42.030          -54.2086  -16262.5792     656.4060
13800.101    0.1955     0.1773     51312       119484.0000   92884.6104  0.713       0.000      47.377          -54.1164  -16234.9178     694.9536
14100.185    0.1995     0.1709     52869       122308.0000   95442.3823  0.707       0.000      50.476          -56.7651  -17029.5417     733.5144
14400.048    0.1987     0.1665     54438       125080.0000   98299.3635  0.700       0.000      52.394          -60.1155  -18034.6351     772.0469
14700.162    0.1906     0.1665     56018       147460.0000  103113.7118  0.783       0.000      56.752          -61.6075  -18482.2406    3283.2817
15000.072    0.1896     0.1665     57599       160412.0000  105975.8544  0.867       0.000      59.887          -58.7657  -17629.7156    5792.8028
15300.097    0.1899     0.1665     59181       176720.0000  109319.3877  0.950       0.000      59.773          -62.0927  -18627.8242    8303.2917
15600.012    0.1890     0.1665     60765       212736.0000  111440.6424  1.033       0.000      60.863          -59.3676  -17810.2676   10812.8545
15900.170    0.1852     0.1665     62358       258704.0000  113727.7765  1.117       0.000      60.889          -59.0059  -17701.7707   13324.4535
16200.041    0.1888     0.1665     63953       302044.0000  116424.0168  1.200       0.000      61.158          -60.7723  -18231.6825   15833.6538
16500.067    0.1800     0.1665     65552       340180.0000  119348.2404  1.393       0.000      62.697          -62.4639  -18739.1698   18344.1515
16800.039    0.1864     0.1665     67145       370832.0000  120676.0680  1.587       0.000      63.255          -57.8887  -17366.5968   20854.1946
17100.149    0.1919     0.1665     68742       396944.0000  122801.7616  1.780       0.000      63.861          -60.7397  -18221.8966   23365.3946
17400.070    0.1890     0.1665     70347       420128.0000  125992.8453  1.973       0.000      65.583          -65.6475  -19694.2609   25875.0099
17700.019    0.1933     0.1614     71951       440908.0000  129146.6272  2.167       0.000      68.340          -67.1269  -20138.0681   28384.8551
18000.134    0.1800     0.1614     73567       459264.0000  130571.6500  2.360       0.000      69.119          -63.4046  -19021.3914   30896.0993
18300.083    0.1870     0.1614     75175       512736.0000  136991.9083  2.687       0.000      68.918          -71.7276  -21518.2717   35782.2290
18600.021    0.1850     0.1614     76813       581268.0000  155000.8798  3.013       0.000      71.348         -110.5266  -33157.9748   40668.1833
18900.123    0.1522     0.1424     78584       647228.0000  174784.1747  3.340       0.000      78.012         -122.9427  -36882.8220   45556.7997
19200.037    0.1522     0.1380     80518       715720.0000  200253.5126  3.667       0.000      77.557         -140.7253  -42217.5849   50442.3640
19500.028    0.1494     0.1349     82542       775108.0000  220012.8264  3.993       0.000      71.217         -124.8286  -37448.5894   55329.1751
19800.083    0.1414     0.1289     84613       823764.0000  247796.1730  4.320       0.000      66.599         -139.7183  -41915.5048   60217.0277
20100.137    0.1421     0.1289     86725       863164.0000  278154.3021  4.813       0.000      77.583         -151.2394  -45371.8060   65104.8710
20400.100    0.1401     0.1276     88857       894860.0000  305381.7903  5.307       0.000      101.835        -158.6571  -47597.1172   69991.2356
20700.061    0.1372     0.1276     91000       920576.0000  322436.1193  5.800       0.000      122.389        -147.4722  -44241.6501   74877.5518
21000.041    0.1342     0.1262     93163       943496.0000  339447.8643  6.293       0.000      133.806        -163.4076  -49022.2679   79764.1835
21300.125    0.1387     0.1238     95340       962512.0000  351563.4345  6.787       0.000      147.475        -157.6918  -47307.5460   84652.5165
21600.073    0.1373     0.1238     97518       977404.0000  361057.4033  7.280       0.000      159.146        -162.8823  -48864.6858   89538.6341
21900.107    0.1402     0.1238     99701       906428.0000  360702.5644  7.617       0.000      163.667        -151.5541  -45466.2409   89538.6341
22200.012    0.1417     0.1238     101882      839320.0000  359977.7991  7.953       0.000      165.908        -155.8869  -46766.0637   89538.6341
22500.057    0.1388     0.1214     104064      786120.0000  358429.5622  8.290       0.000      164.674        -152.9374  -45881.2305   89538.6341
22800.080    0.1402     0.1214     106247      742528.0000  359415.9160  8.627       0.000      166.644        -160.8234  -48247.0072   89538.6341
23100.124    0.1403     0.1214     108431      704744.0000  360294.2439  8.963       0.000      167.397        -160.6544  -48196.3305   89538.6341
23400.053    0.1369     0.1214     110614      671724.0000  359660.5650  9.300       0.000      167.880        -155.7729  -46731.8619   89538.6341
23700.035    0.1373     0.1214     112796      643252.0000  359890.5211  9.443       0.000      167.489        -160.3680  -48110.3986   89538.6341
24000.016    0.1392     0.1214     114981      620132.0000  361587.0582  9.587       0.000      167.103        -163.3620  -49008.5900   89538.6341
24300.081    0.1380     0.1214     117166      598888.0000  360589.6590  9.730       0.000      170.590        -156.5737  -46972.1186   89538.6341
24600.088    0.1322     0.1214     119350      580252.0000  361577.2645  9.873       0.000      168.894        -163.3179  -48995.3679   89538.6341
24900.050    0.1410     0.1214     121541      565184.0000  362555.7982  10.017      0.000      170.009        -161.8703  -48561.0797   89538.6341
25200.121    0.1372     0.1214     123724      550384.0000  360810.3962  10.160      0.000      171.809        -156.2727  -46881.8188   89538.6341
25500.119    0.1393     0.1214     125910      537396.0000  361118.1549  10.430      0.000      169.475        -161.0704  -48321.1168   89538.6341
25800.038    0.1341     0.1209     128094      525656.0000  360810.4649  10.700      0.000      170.219        -158.0504  -47415.1317   89538.6341
26100.050    0.1405     0.1202     130283      515648.0000  361581.9090  10.970      0.000      168.632        -161.8030  -48540.8999   89538.6341
26400.113    0.1408     0.1202     132463      506180.0000  359168.3664  11.240      0.000      172.244        -150.6246  -45187.3657   89538.6341
26700.062    0.1363     0.1202     134641      497928.0000  358090.1934  11.510      0.000      166.934        -154.1829  -46254.8560   89538.6341
27000.075    0.1354     0.1202     136821      490616.0000  358295.5010  11.780      0.000      166.002        -155.4090  -46622.7062   89538.6341
27300.051    0.1401     0.1202     139004      484260.0000  359840.0660  12.093      0.000      167.021        -159.0991  -47729.7335   89538.6341
27600.034    0.1396     0.1202     141189      478436.0000  362671.8029  12.407      0.000      166.720        -163.9354  -49180.6064   89538.6341
27900.070    0.1368     0.1202     143374      473068.0000  363276.6002  12.720      0.000      169.904        -157.6712  -47301.3480   89538.6341
28200.050    0.1396     0.1202     145558      468860.0000  364677.6739  13.033      0.000      169.836        -160.9705  -48291.1497   89538.6341
28500.095    0.1396     0.1202     147743      464428.0000  364183.2434  13.347      0.000      172.714        -156.3625  -46908.7618   89538.6341
28800.098    0.1367     0.1202     149929      460324.0000  364570.4137  13.660      0.000      171.418        -160.0562  -48016.8533   89538.6341
29100.052    0.1394     0.1202     152112      456420.0000  364695.4995  13.833      0.000      171.153        -158.6688  -47600.6527   89538.6341
29400.057    0.1354     0.1202     154299      453120.0000  366657.4688  14.007      0.000      171.207        -163.8148  -49144.4474   89538.6341
29700.127    0.1383     0.1202     156485      449268.0000  365471.8669  14.180      0.000      173.739        -153.4304  -46029.1167   89538.6341
30000.076    0.1382     0.1202     158666      445696.0000  364157.2951  14.353      0.000      171.212        -154.0042  -46201.2665   89538.6341
30300.062    0.1400     0.1202     160845      441716.0000  362079.4825  14.527      0.000      170.554        -149.9187  -44975.6075   89538.6341
30600.009    0.1403     0.1202     163023      438584.0000  363119.9764  14.700      0.000      168.538        -158.8961  -47668.8306   89538.6341
30900.014    0.1408     0.1202     165208      436480.0000  366745.8023  14.833      0.000      169.565        -165.8397  -49751.9001   89538.6341
31200.130    0.1421     0.1197     167391      434264.0000  368417.9252  14.967      0.000      171.033        -160.6251  -48187.5161   89538.6341
31500.132    0.1376     0.1197     169578      431828.0000  370096.6086  15.100      0.000      172.515        -162.7963  -48838.8921   89538.6341
31800.039    0.1377     0.1197     171761      429440.0000  368838.5493  15.233      0.000      173.966        -154.5404  -46362.1134   89538.6341
32100.041    0.1412     0.1197     173946      426808.0000  367500.9395  15.367      0.000      171.425        -153.0149  -45904.4626   89538.6341
32400.002    0.1412     0.1197     176131      424868.0000  367430.8618  15.500      0.000      172.063        -157.1188  -47135.6330   89538.6341
32700.008    0.1425     0.1197     178312      422808.0000  368518.0274  15.660      0.000      172.232        -160.3908  -48117.2476   89538.6341
33000.095    0.1432     0.1197     180498      421464.0000  369778.3274  15.820      0.000      171.542        -159.4714  -47841.4111   89538.6341
33300.137    0.1397     0.1197     182684      419344.0000  370717.0384  15.980      0.000      174.113        -160.5976  -48179.2843   89538.6341
33600.073    0.1361     0.1197     184873      418028.0000  372092.8239  16.140      0.000      172.696        -161.2933  -48388.0017   89538.6341
33900.036    0.1400     0.1197     187056      416224.0000  370871.0466  16.300      0.000      174.472        -153.7100  -46112.9890   89538.6341
34200.026    0.1379     0.1197     189239      414248.0000  370498.8619  16.460      0.000      173.832        -156.5642  -46969.2524   89538.6341
34500.046    0.1421     0.1197     191423      412804.0000  371067.0020  16.703      0.000      173.844        -158.4937  -47548.1054   89538.6341
34800.041    0.1373     0.1197     193609      411868.0000  374212.3510  16.947      0.000      173.554        -167.5183  -50255.4783   89538.6341
35100.083    0.1359     0.1197     195796      410984.0000  374363.7995  17.190      0.000      176.736        -159.0012  -47700.3546   89538.6341
35400.024    0.1411     0.1197     197981      409652.0000  373475.0879  17.433      0.000      177.097        -157.5880  -47276.3906   89538.6341
35700.128    0.1390     0.1197     200168      408720.0000  374425.2017  17.677      0.000      175.845        -162.3366  -48700.9767   89538.6341
36000.093    0.1387     0.1197     202352      406864.0000  372217.3196  17.920      0.000      177.532        -151.8053  -45541.5924   89538.6341
36300.094    0.1320     0.1197     204532      405672.0000  371330.1763  18.380      0.000      173.853        -153.8533  -46155.9889   89538.6341
36600.143    0.1434     0.1197     206716      405196.0000  373043.1285  18.840      0.000      175.309        -161.1313  -48339.3873   89538.6341
36900.126    0.1363     0.1197     208899      404564.0000  374036.1524  19.300      0.000      175.119        -159.4765  -47842.9605   89538.6341
37200.089    0.1361     0.1197     211086      404060.0000  374774.8441  19.760      0.000      176.794        -159.4848  -47845.4438   89538.6341
37500.108    0.1390     0.1197     213268      403324.0000  374111.0777  20.220      0.000      178.400        -155.0804  -46524.1273   89538.6341
37800.008    0.1452     0.1197     215451      402904.0000  375317.5529  20.680      0.000      175.069        -160.4101  -48123.0317   89538.6341
38100.093    0.1352     0.1197     217639      402788.0000  377062.3715  21.337      0.000      178.503        -161.4596  -48437.8880   89538.6341
38400.074    0.1412     0.1197     219820      401980.0000  375769.4146  21.993      0.000      180.482        -153.7568  -46127.0418   89538.6341
38700.072    0.1411     0.1197     222006      401544.0000  376467.3630  22.650      0.000      179.377        -159.7623  -47928.6815   89538.6341
39000.087    0.1375     0.1197     224189      401484.0000  376811.1402  23.307      0.000      179.970        -157.4253  -47227.5792   89538.6341
39300.093    0.1374     0.1197     226371      400940.0000  377509.2283  23.963      0.000      180.090        -158.6773  -47603.1949   89538.6341
39600.139    0.1415     0.1197     228557      401240.0000  379280.0539  24.620      0.000      179.861        -160.8755  -48262.6380   89538.6341
39900.057    0.1397     0.1197     230742      400796.0000  380474.1806  25.107      0.000      183.086        -160.8237  -48247.1054   89538.6341
40200.082    0.1398     0.1197     232931      400724.0000  381208.5795  25.593      0.000      181.045        -159.3302  -47799.0733   89538.6341
40500.118    0.1377     0.1197     235116      400516.0000  381183.0535  26.080      0.000      184.165        -157.2581  -47177.4182   89538.6341
40800.121    0.1377     0.1197     237302      400212.0000  380759.3882  26.567      0.000      183.072        -155.8962  -46768.8683   89538.6341
41100.086    0.1436     0.1197     239486      399900.0000  380100.9578  27.053      0.000      182.128        -154.7081  -46412.4275   89538.6341
41400.005    0.1390     0.1197     241673      399812.0000  381982.3329  27.540      0.000      181.773        -160.5646  -48169.3705   89538.6341
41700.074    0.1347     0.1197     243860      399944.0000  383672.9416  27.733      0.000      186.192        -161.6706  -48501.1946   89538.6341
42000.129    0.1395     0.1197     246049      400292.0000  385925.6076  27.927      0.000      186.707        -165.4090  -49622.7092   89538.6341
42300.018    0.1361     0.1197     248239      400096.0000  385849.1584  28.120      0.000      188.201        -158.7031  -47610.9243   89538.6341
42600.020    0.1394     0.1197     250426      399396.0000  385065.7038  28.313      0.000      187.281        -156.8316  -47049.4766   89538.6341
42900.109    0.1380     0.1197     252615      399516.0000  384783.9597  28.507      0.000      186.006        -156.5869  -46976.0607   89538.6341
43200.006    0.1357     0.1197     254799      399324.0000  384829.2255  28.700      0.000      185.799        -157.4161  -47224.8255   89538.6341
43500.006    0.1352     0.1197     256987      399112.0000  385241.8770  28.647      0.000      184.726        -158.4057  -47521.7157   89538.6341
43800.005    0.1369     0.1197     259173      399168.0000  386215.0411  28.593      0.000      185.774        -160.4314  -48129.4335   89538.6341
44100.060    0.1417     0.1197     261365      399180.0000  387125.4583  28.540      0.000      186.199        -160.4563  -48136.8775   89538.6341
44400.106    0.1372     0.1197     263556      399108.0000  388109.2417  28.487      0.000      186.777        -161.4549  -48436.4805   89538.6341
44700.010    0.1382     0.1197     265744      399472.0000  388575.8299  28.433      0.000      186.462        -159.3052  -47791.5702   89538.6341
45000.066    0.1316     0.1197     267936      399112.0000  387526.6311  28.380      0.000      186.896        -154.9085  -46472.5580   89538.6341
45300.051    0.1352     0.1197     270122      398808.0000  386359.7570  28.180      0.000      186.346        -155.3488  -46604.6495   89538.6341
45600.053    0.1329     0.1197     272313      399216.0000  389299.2907  27.980      0.000      185.377        -166.9120  -50073.5914   89538.6341
45900.023    0.1332     0.1197     274501      399884.0000  390106.6418  27.780      0.000      187.832        -161.3493  -48404.7921   89538.6341
46200.054    0.1416     0.1197     276694      400152.0000  391514.5711  27.580      0.000      188.265        -164.9622  -49488.6469   89538.6341
46500.088    0.1408     0.1197     278884      399860.0000  390777.3152  27.380      0.000      188.637        -158.0733  -47422.0005   89538.6341
46800.119    0.1396     0.1197     281076      400164.0000  391564.1378  27.180      0.000      187.860        -163.6554  -49096.6139   89538.6341
47100.117    0.1377     0.1197     283266      400084.0000  391523.7590  26.910      0.000      188.377        -161.7216  -48516.4888   89538.6341
47400.104    0.1373     0.1197     285453      399536.0000  389555.5025  26.640      0.000      187.193        -154.7952  -46438.5511   89538.6341
47700.061    0.1399     0.1197     287640      399384.0000  389377.3258  26.370      0.000      185.216        -158.0415  -47412.4603   89538.6341
48000.095    0.1337     0.1197     289828      399744.0000  389650.9567  26.100      0.000      186.158        -160.2000  -48059.9969   89538.6341
48300.013    0.1363     0.1197     292015      399572.0000  388708.5353  25.830      0.000      184.728        -156.2419  -46872.5631   89538.6341
48600.020    0.1380     0.1197     294206      400900.0000  391450.6268  25.560      0.000      184.115        -167.8904  -50367.1230   89538.6341
48900.050    0.1381     0.1197     296396      402024.0000  390930.9269  25.263      0.000      185.697        -157.4421  -47232.6377   89538.6341
49200.067    0.1391     0.1197     298584      402576.0000  390114.2206  24.967      0.000      184.791        -157.9623  -47388.6782   89538.6341
49500.020    0.1353     0.1197     300773      403500.0000  390818.1231  24.670      0.000      184.740        -161.9575  -48587.2502   89538.6341
49800.123    0.1389     0.1197     302962      403732.0000  391050.3575  24.373      0.000      184.418        -160.5852  -48175.5504   89538.6341
50100.021    0.1407     0.1197     305148      404012.0000  390172.2491  24.077      0.000      184.968        -157.0311  -47109.3229   89538.6341
50400.088    0.1354     0.1197     307337      404252.0000  389962.0169  23.780      0.000      184.175        -159.8512  -47955.3640   89538.6341
50700.068    0.1404     0.1197     309525      403904.0000  390592.4350  23.493      0.000      182.616        -161.5278  -48458.3456   89538.6341
51000.026    0.1355     0.1197     311714      404296.0000  390567.3426  23.207      0.000      183.186        -158.5722  -47571.6493   89538.6341
51300.085    0.1374     0.1197     313899      404128.0000  387919.7285  22.920      0.000      183.379        -151.6225  -45486.7393   89538.6341
51600.045    0.1326     0.1197     316084      403940.0000  387911.6573  22.633      0.000      179.101        -158.6244  -47587.3233   89538.6341
51900.062    0.1374     0.1197     318271      404100.0000  389319.5057  22.347      0.000      179.719        -160.6388  -48191.6488   89538.6341
52200.000    0.1343     0.1197     320454      404028.0000  387447.7703  22.060      0.000      180.206        -151.3440  -45403.2090   89538.6341
52500.065    0.1381     0.1197     322642      404456.0000  389296.6207  21.797      0.000      177.758        -163.1290  -48938.6938   89538.6341
52800.085    0.1357     0.1197     324830      405024.0000  389852.4752  21.533      0.000      180.557        -159.3029  -47790.8796   89538.6341
53100.047    0.1342     0.1197     327018      405148.0000  391219.0511  21.270      0.000      180.273        -164.2390  -49271.7019   89538.6341
53400.057    0.1388     0.1197     329207      405780.0000  391880.2633  21.007      0.000      181.717        -161.7561  -48526.8188   89538.6341
53700.115    0.1386     0.1197     331396      405708.0000  391730.8115  20.743      0.000      182.215        -161.1917  -48357.5207   89538.6341
54000.037    0.1408     0.1197     333579      405104.0000  388394.3720  20.480      0.000      180.876        -149.0262  -44707.8554   89538.6341
54300.000    0.1337     0.1197     335762      404832.0000  388184.9204  20.240      0.000      177.385        -158.3638  -47509.1347   89538.6341
54600.044    0.1364     0.1197     337948      405512.0000  389063.6694  20.000      0.000      177.890        -159.7700  -47930.9915   89538.6341
54900.027    0.1327     0.1197     340135      405872.0000  390518.9497  19.760      0.000      177.405        -162.2998  -48689.9480   89538.6341
55200.081    0.1338     0.1197     342327      406952.0000  393584.8264  19.520      0.000      178.181        -167.1510  -50145.3047   89538.6341
55500.101    0.1313     0.1197     344514      407104.0000  393133.7566  19.280      0.000      182.062        -160.0524  -48015.7138   89538.6341
55800.107    0.1366     0.1197     346702      406884.0000  390844.6472  19.040      0.000      179.840        -154.8634  -46459.0162   89538.6341
56100.041    0.1410     0.1197     348887      406996.0000  391182.7623  18.827      0.000      179.014        -161.9521  -48585.6434   89538.6341
56400.130    0.1397     0.1197     351075      407420.0000  392015.6024  18.613      0.000      177.639        -161.4047  -48421.3964   89538.6341
56700.064    0.1371     0.1197     353262      407824.0000  392988.0610  18.400      0.000      179.617        -163.3274  -48998.2249   89538.6341
57000.039    0.1383     0.1197     355451      408332.0000  393688.7725  18.187      0.000      178.125        -162.3603  -48708.0920   89538.6341
57300.115    0.1361     0.1189     357640      408556.0000  391901.7057  17.973      0.000      178.720        -154.6337  -46390.0955   89538.6341
57600.060    0.1350     0.1189     359822      407792.0000  388909.9933  17.760      0.000      175.701        -150.2673  -45080.2042   89538.6341
57900.120    0.1384     0.1189     362007      407780.0000  388924.1562  17.567      0.000      174.508        -158.4874  -47546.2231   89538.6341
58200.063    0.1369     0.1189     364190      408244.0000  391032.5311  17.373      0.000      174.364        -164.0382  -49211.4654   89538.6341
58500.122    0.1437     0.1189     366374      408420.0000  391937.9741  17.180      0.000      175.482        -160.3926  -48117.7923   89538.6341
58800.061    0.1373     0.1189     368559      408580.0000  391109.9372  16.987      0.000      175.774        -155.5642  -46669.2562   89538.6341
59100.114    0.1316     0.1189     370744      408528.0000  390043.1220  16.793      0.000      175.918        -156.1194  -46835.8274   89538.6341
59400.122    0.1369     0.1189     372927      408400.0000  390674.5741  16.600      0.000      174.160        -161.0863  -48325.8973   89538.6341
59700.052    0.1375     0.1189     375114      408940.0000  391641.7438  16.430      0.000      174.212        -161.3684  -48410.5335   89538.6341
60000.045    0.1371     0.1189     377298      408588.0000  389683.8059  16.260      0.000      177.061        -152.9233  -45876.9955   89538.6341
60300.056    0.1372     0.1189     379483      408900.0000  391388.8071  16.090      0.000      172.381        -163.3594  -49007.8122   89538.6341
60600.014    0.1393     0.1189     381670      409732.0000  393135.0639  15.920      0.000      174.290        -162.7412  -48822.3493   89538.6341
60900.038    0.1377     0.1189     383855      409612.0000  392357.8616  15.750      0.000      176.167        -157.7714  -47331.4060   89538.6341
61200.121    0.1432     0.1189     386041      409684.0000  392112.8556  15.580      0.000      173.936        -159.0998  -47729.9284   89538.6341
61500.087    0.1352     0.1189     388222      409824.0000  392166.8801  15.430      0.000      174.433        -158.6067  -47582.0085   89538.6341
61800.084    0.1325     0.1189     390408      410116.0000  393113.0869  15.280      0.000      174.115        -162.4099  -48722.9694   89538.6341
62100.003    0.1406     0.1189     392593      410444.0000  392874.2170  15.130      0.000      174.719        -157.4681  -47240.4373   89538.6341
62400.075    0.1395     0.1189     394782      410876.0000  395713.0945  14.980      0.000      173.584        -168.8887  -50666.6010   89538.6341
62700.023    0.1380     0.1189     396970      411064.0000  394932.3712  14.830      0.000      174.751        -156.8260  -47047.8102   89538.6341
63000.062    0.1384     0.1189     399154      410496.0000  392075.7028  14.680      0.000      174.679        -151.5513  -45465.4013   89538.6341
63300.035    0.1408     0.1189     401337      410276.0000  390937.4174  14.540      0.000      173.068        -155.0698  -46520.9365   89538.6341
63600.015    0.1326     0.1189     403521      410760.0000  392321.8878  14.400      0.000      170.755        -161.7121  -48513.6368   89538.6341
63900.030    0.1326     0.1189     405707      411436.0000  394575.3145  14.260      0.000      171.991        -164.8850  -49465.5000   89538.6341
64200.024    0.1374     0.1189     407894      411900.0000  394810.0520  14.120      0.000      172.999        -158.4244  -47527.3329   89538.6341
64500.031    0.1378     0.1189     410080      412304.0000  394371.0188  13.980      0.000      173.266        -158.2115  -47463.4492   89538.6341
64800.063    0.1409     0.1189     412266      412296.0000  394602.7126  13.840      0.000      173.713        -159.9151  -47974.5397   89538.6341
```

## tail $LF_WORK/run_aug2021_proto_fg_W1_2m_barec_t1/results/res.mass

```
$ tail -n 400 /home/mgeldokla/scratch/lisflood/run_aug2021_proto_fg_W1_2m_barec_t1/results/res.mass
Time         Tstep      MinTstep   NumTsteps    Area         Vol         Qin         Hds        Qout          Qerror       Verror       Rain-(Inf+Evap)
0.873        0.8734     1.0000     1            65360.0000   15575.5520  4.360       0.000      9.102            -0.1908     -57.2300       0.0000
300.229      0.3294     0.2856     876         107680.0000   16980.0670  3.824       0.000      3.179            -4.2616   -1278.4661       0.0000
600.309      0.3709     0.2856     1736        104652.0000   17801.6688  3.287       0.000      3.819            -2.6205    -786.1538       0.0000
900.309      0.3662     0.2856     2568        101856.0000   18137.9991  2.750       0.000      4.501            -2.4713    -741.3955       0.0000
1200.089     0.3808     0.2856     3392         96860.0000   18222.4378  2.214       0.000      4.903            -3.2366    -970.9798       0.0000
1500.082     0.3680     0.2856     4204         92400.0000   18476.0076  1.677       0.000      4.068            -3.5137   -1054.1095       0.0000
1800.312     0.3626     0.2856     5025         90240.0000   18887.4808  1.140       0.000      4.297            -3.9986   -1199.5796       0.0000
2100.264     0.3558     0.2856     5872         86916.0000   19359.6348  1.097       0.000      4.783            -4.9230   -1476.8996       0.0000
2400.188     0.3290     0.2856     6740         83340.0000   19756.9608  1.053       0.000      4.998            -5.1910   -1557.3107       0.0000
2700.244     0.3285     0.2856     7633         79764.0000   20415.2948  1.010       0.000      5.869            -6.5167   -1955.0012       0.0000
3000.194     0.3274     0.2856     8541         78268.0000   20658.7368  0.967       0.000      6.196            -6.0159   -1804.7672       0.0000
3300.255     0.3300     0.2856     9461         76852.0000   21067.1843  0.923       0.000      6.662            -6.7563   -2026.8854       0.0000
3600.031     0.3288     0.2856     10391        75828.0000   21490.8301  0.880       0.000      6.784            -7.1037   -2131.1227       0.0000
3900.112     0.3226     0.2856     11335        74176.0000   21788.0625  0.880       0.000      6.857            -7.0113   -2103.3771       0.0000
4200.277     0.3010     0.2845     12293        72884.0000   22347.7774  0.880       0.000      7.310            -7.9173   -2375.1883       0.0000
4500.076     0.3180     0.2845     13250        71508.0000   22540.7080  0.880       0.000      7.167            -7.0533   -2116.0035       0.0000
4800.205     0.2996     0.2736     14212        70440.0000   22905.3610  0.880       0.000      7.412            -7.4972   -2249.1642       0.0000
5100.177     0.3128     0.2736     15181        69256.0000   23325.9638  0.880       0.000      7.645            -7.9852   -2395.5484       0.0000
5400.113     0.3050     0.2682     16154        68060.0000   23656.8947  0.880       0.000      7.787            -7.9778   -2393.3303       0.0000
5700.197     0.3071     0.2682     17128        67688.0000   23797.5918  0.887       0.000      6.876            -7.2048   -2161.4481       0.0000
6000.181     0.3042     0.2682     18112        67948.0000   24515.4183  0.893       0.000      7.935            -9.1916   -2757.4885       0.0000
6300.217     0.3037     0.2682     19105        68204.0000   24804.4499  0.900       0.000      8.349            -8.3274   -2498.2277       0.0000
6600.156     0.2983     0.2682     20107        68420.0000   25235.7431  0.907       0.000      7.950            -8.8866   -2665.9664       0.0000
6900.201     0.2907     0.2682     21112        68848.0000   25702.8967  0.913       0.000      8.751            -9.1211   -2736.3262       0.0000
7200.122     0.2982     0.2657     22128        69760.0000   26149.6909  0.920       0.000      8.774            -9.6013   -2880.3989       0.0000
7500.024     0.2904     0.2657     23148        70076.0000   26399.1480  0.913       0.000      8.706            -8.8676   -2660.2831      25.7793
7800.129     0.3007     0.2657     24167        71124.0000   26727.6281  0.907       0.000      8.859            -9.0210   -2706.2903      51.5760
8100.235     0.2891     0.2657     25186        71336.0000   27205.4326  0.900       0.000      9.449            -9.9280   -2978.3952      77.3728
8400.073     0.2741     0.2617     26214        71004.0000   28900.9432  0.893       0.000      9.823           -14.2269   -4268.0629     103.1466
8700.154     0.2414     0.2404     27337        70372.0000   32484.3446  0.887       0.000      9.072           -20.5924   -6177.7208     128.9412
9000.185     0.2446     0.2248     28546        70756.0000   35398.6107  0.880       0.000      7.551           -16.9896   -5096.8671     154.7316
9300.045     0.2330     0.2059     29814        71740.0000   39528.2942  0.867       0.000      7.447           -20.1033   -6030.9929     180.5072
9600.206     0.2359     0.2055     31116        72808.0000   43287.3625  0.853       0.000      9.982           -20.0781   -6023.4214     206.3087
9900.184     0.2198     0.2055     32440        73988.0000   46331.1964  0.840       0.000      13.008          -20.8350   -6250.5100     232.0945
10200.205    0.2266     0.2015     33776        75228.0000   49017.5309  0.827       0.000      15.426          -22.4156   -6724.6707     257.8840
10500.084    0.2176     0.1982     35139        78204.0000   53375.4319  0.813       0.000      18.968          -30.7104   -9213.1246     283.6613
10800.030    0.2202     0.1906     36543        82916.0000   57980.3009  0.800       0.000      21.391          -34.4481  -10334.4292     309.4444
11100.151    0.2171     0.1906     37974        90860.0000   61946.6828  0.790       0.000      23.551          -34.7534  -10426.0167     348.0098
11400.168    0.2137     0.1865     39415        96632.0000   65965.6489  0.780       0.000      24.137          -36.3884  -10916.5268     386.5621
11700.131    0.2054     0.1818     40866       100380.0000   69816.3482  0.770       0.000      25.010          -36.3975  -10919.2382     425.1074
12000.122    0.2071     0.1789     42324       103524.0000   73499.5594  0.760       0.000      27.928          -37.9763  -11392.8850     463.6562
12300.047    0.2050     0.1789     43784       105968.0000   75722.4061  0.750       0.000      30.999          -36.2442  -10873.2561     502.1966
12600.027    0.2017     0.1789     45250       107816.0000   77470.3021  0.740       0.000      33.191          -37.2523  -11175.6846     540.7440
12900.088    0.2069     0.1789     46729       109372.0000   79660.6944  0.733       0.000      35.026          -40.6736  -12202.0936     579.3019
13200.043    0.1993     0.1789     48235       112068.0000   84959.4949  0.727       0.000      36.587          -52.3602  -15708.0529     617.8461
13500.120    0.1969     0.1780     49769       116584.0000   89774.9942  0.720       0.000      42.030          -54.2086  -16262.5792     656.4060
13800.101    0.1955     0.1773     51312       119484.0000   92884.6104  0.713       0.000      47.377          -54.1164  -16234.9178     694.9536
14100.185    0.1995     0.1709     52869       122308.0000   95442.3823  0.707       0.000      50.476          -56.7651  -17029.5417     733.5144
14400.048    0.1987     0.1665     54438       125080.0000   98299.3635  0.700       0.000      52.394          -60.1155  -18034.6351     772.0469
14700.162    0.1906     0.1665     56018       147460.0000  103113.7118  0.783       0.000      56.752          -61.6075  -18482.2406    3283.2817
15000.072    0.1896     0.1665     57599       160412.0000  105975.8544  0.867       0.000      59.887          -58.7657  -17629.7156    5792.8028
15300.097    0.1899     0.1665     59181       176720.0000  109319.3877  0.950       0.000      59.773          -62.0927  -18627.8242    8303.2917
15600.012    0.1890     0.1665     60765       212736.0000  111440.6424  1.033       0.000      60.863          -59.3676  -17810.2676   10812.8545
15900.170    0.1852     0.1665     62358       258704.0000  113727.7765  1.117       0.000      60.889          -59.0059  -17701.7707   13324.4535
16200.041    0.1888     0.1665     63953       302044.0000  116424.0168  1.200       0.000      61.158          -60.7723  -18231.6825   15833.6538
16500.067    0.1800     0.1665     65552       340180.0000  119348.2404  1.393       0.000      62.697          -62.4639  -18739.1698   18344.1515
16800.039    0.1864     0.1665     67145       370832.0000  120676.0680  1.587       0.000      63.255          -57.8887  -17366.5968   20854.1946
17100.149    0.1919     0.1665     68742       396944.0000  122801.7616  1.780       0.000      63.861          -60.7397  -18221.8966   23365.3946
17400.070    0.1890     0.1665     70347       420128.0000  125992.8453  1.973       0.000      65.583          -65.6475  -19694.2609   25875.0099
17700.019    0.1933     0.1614     71951       440908.0000  129146.6272  2.167       0.000      68.340          -67.1269  -20138.0681   28384.8551
18000.134    0.1800     0.1614     73567       459264.0000  130571.6500  2.360       0.000      69.119          -63.4046  -19021.3914   30896.0993
18300.083    0.1870     0.1614     75175       512736.0000  136991.9083  2.687       0.000      68.918          -71.7276  -21518.2717   35782.2290
18600.021    0.1850     0.1614     76813       581268.0000  155000.8798  3.013       0.000      71.348         -110.5266  -33157.9748   40668.1833
18900.123    0.1522     0.1424     78584       647228.0000  174784.1747  3.340       0.000      78.012         -122.9427  -36882.8220   45556.7997
19200.037    0.1522     0.1380     80518       715720.0000  200253.5126  3.667       0.000      77.557         -140.7253  -42217.5849   50442.3640
19500.028    0.1494     0.1349     82542       775108.0000  220012.8264  3.993       0.000      71.217         -124.8286  -37448.5894   55329.1751
19800.083    0.1414     0.1289     84613       823764.0000  247796.1730  4.320       0.000      66.599         -139.7183  -41915.5048   60217.0277
20100.137    0.1421     0.1289     86725       863164.0000  278154.3021  4.813       0.000      77.583         -151.2394  -45371.8060   65104.8710
20400.100    0.1401     0.1276     88857       894860.0000  305381.7903  5.307       0.000      101.835        -158.6571  -47597.1172   69991.2356
20700.061    0.1372     0.1276     91000       920576.0000  322436.1193  5.800       0.000      122.389        -147.4722  -44241.6501   74877.5518
21000.041    0.1342     0.1262     93163       943496.0000  339447.8643  6.293       0.000      133.806        -163.4076  -49022.2679   79764.1835
21300.125    0.1387     0.1238     95340       962512.0000  351563.4345  6.787       0.000      147.475        -157.6918  -47307.5460   84652.5165
21600.073    0.1373     0.1238     97518       977404.0000  361057.4033  7.280       0.000      159.146        -162.8823  -48864.6858   89538.6341
21900.107    0.1402     0.1238     99701       906428.0000  360702.5644  7.617       0.000      163.667        -151.5541  -45466.2409   89538.6341
22200.012    0.1417     0.1238     101882      839320.0000  359977.7991  7.953       0.000      165.908        -155.8869  -46766.0637   89538.6341
22500.057    0.1388     0.1214     104064      786120.0000  358429.5622  8.290       0.000      164.674        -152.9374  -45881.2305   89538.6341
22800.080    0.1402     0.1214     106247      742528.0000  359415.9160  8.627       0.000      166.644        -160.8234  -48247.0072   89538.6341
23100.124    0.1403     0.1214     108431      704744.0000  360294.2439  8.963       0.000      167.397        -160.6544  -48196.3305   89538.6341
23400.053    0.1369     0.1214     110614      671724.0000  359660.5650  9.300       0.000      167.880        -155.7729  -46731.8619   89538.6341
23700.035    0.1373     0.1214     112796      643252.0000  359890.5211  9.443       0.000      167.489        -160.3680  -48110.3986   89538.6341
24000.016    0.1392     0.1214     114981      620132.0000  361587.0582  9.587       0.000      167.103        -163.3620  -49008.5900   89538.6341
24300.081    0.1380     0.1214     117166      598888.0000  360589.6590  9.730       0.000      170.590        -156.5737  -46972.1186   89538.6341
24600.088    0.1322     0.1214     119350      580252.0000  361577.2645  9.873       0.000      168.894        -163.3179  -48995.3679   89538.6341
24900.050    0.1410     0.1214     121541      565184.0000  362555.7982  10.017      0.000      170.009        -161.8703  -48561.0797   89538.6341
25200.121    0.1372     0.1214     123724      550384.0000  360810.3962  10.160      0.000      171.809        -156.2727  -46881.8188   89538.6341
25500.119    0.1393     0.1214     125910      537396.0000  361118.1549  10.430      0.000      169.475        -161.0704  -48321.1168   89538.6341
25800.038    0.1341     0.1209     128094      525656.0000  360810.4649  10.700      0.000      170.219        -158.0504  -47415.1317   89538.6341
26100.050    0.1405     0.1202     130283      515648.0000  361581.9090  10.970      0.000      168.632        -161.8030  -48540.8999   89538.6341
26400.113    0.1408     0.1202     132463      506180.0000  359168.3664  11.240      0.000      172.244        -150.6246  -45187.3657   89538.6341
26700.062    0.1363     0.1202     134641      497928.0000  358090.1934  11.510      0.000      166.934        -154.1829  -46254.8560   89538.6341
27000.075    0.1354     0.1202     136821      490616.0000  358295.5010  11.780      0.000      166.002        -155.4090  -46622.7062   89538.6341
27300.051    0.1401     0.1202     139004      484260.0000  359840.0660  12.093      0.000      167.021        -159.0991  -47729.7335   89538.6341
27600.034    0.1396     0.1202     141189      478436.0000  362671.8029  12.407      0.000      166.720        -163.9354  -49180.6064   89538.6341
27900.070    0.1368     0.1202     143374      473068.0000  363276.6002  12.720      0.000      169.904        -157.6712  -47301.3480   89538.6341
28200.050    0.1396     0.1202     145558      468860.0000  364677.6739  13.033      0.000      169.836        -160.9705  -48291.1497   89538.6341
28500.095    0.1396     0.1202     147743      464428.0000  364183.2434  13.347      0.000      172.714        -156.3625  -46908.7618   89538.6341
28800.098    0.1367     0.1202     149929      460324.0000  364570.4137  13.660      0.000      171.418        -160.0562  -48016.8533   89538.6341
29100.052    0.1394     0.1202     152112      456420.0000  364695.4995  13.833      0.000      171.153        -158.6688  -47600.6527   89538.6341
29400.057    0.1354     0.1202     154299      453120.0000  366657.4688  14.007      0.000      171.207        -163.8148  -49144.4474   89538.6341
29700.127    0.1383     0.1202     156485      449268.0000  365471.8669  14.180      0.000      173.739        -153.4304  -46029.1167   89538.6341
30000.076    0.1382     0.1202     158666      445696.0000  364157.2951  14.353      0.000      171.212        -154.0042  -46201.2665   89538.6341
30300.062    0.1400     0.1202     160845      441716.0000  362079.4825  14.527      0.000      170.554        -149.9187  -44975.6075   89538.6341
30600.009    0.1403     0.1202     163023      438584.0000  363119.9764  14.700      0.000      168.538        -158.8961  -47668.8306   89538.6341
30900.014    0.1408     0.1202     165208      436480.0000  366745.8023  14.833      0.000      169.565        -165.8397  -49751.9001   89538.6341
31200.130    0.1421     0.1197     167391      434264.0000  368417.9252  14.967      0.000      171.033        -160.6251  -48187.5161   89538.6341
31500.132    0.1376     0.1197     169578      431828.0000  370096.6086  15.100      0.000      172.515        -162.7963  -48838.8921   89538.6341
31800.039    0.1377     0.1197     171761      429440.0000  368838.5493  15.233      0.000      173.966        -154.5404  -46362.1134   89538.6341
32100.041    0.1412     0.1197     173946      426808.0000  367500.9395  15.367      0.000      171.425        -153.0149  -45904.4626   89538.6341
32400.002    0.1412     0.1197     176131      424868.0000  367430.8618  15.500      0.000      172.063        -157.1188  -47135.6330   89538.6341
32700.008    0.1425     0.1197     178312      422808.0000  368518.0274  15.660      0.000      172.232        -160.3908  -48117.2476   89538.6341
33000.095    0.1432     0.1197     180498      421464.0000  369778.3274  15.820      0.000      171.542        -159.4714  -47841.4111   89538.6341
33300.137    0.1397     0.1197     182684      419344.0000  370717.0384  15.980      0.000      174.113        -160.5976  -48179.2843   89538.6341
33600.073    0.1361     0.1197     184873      418028.0000  372092.8239  16.140      0.000      172.696        -161.2933  -48388.0017   89538.6341
33900.036    0.1400     0.1197     187056      416224.0000  370871.0466  16.300      0.000      174.472        -153.7100  -46112.9890   89538.6341
34200.026    0.1379     0.1197     189239      414248.0000  370498.8619  16.460      0.000      173.832        -156.5642  -46969.2524   89538.6341
34500.046    0.1421     0.1197     191423      412804.0000  371067.0020  16.703      0.000      173.844        -158.4937  -47548.1054   89538.6341
34800.041    0.1373     0.1197     193609      411868.0000  374212.3510  16.947      0.000      173.554        -167.5183  -50255.4783   89538.6341
35100.083    0.1359     0.1197     195796      410984.0000  374363.7995  17.190      0.000      176.736        -159.0012  -47700.3546   89538.6341
35400.024    0.1411     0.1197     197981      409652.0000  373475.0879  17.433      0.000      177.097        -157.5880  -47276.3906   89538.6341
35700.128    0.1390     0.1197     200168      408720.0000  374425.2017  17.677      0.000      175.845        -162.3366  -48700.9767   89538.6341
36000.093    0.1387     0.1197     202352      406864.0000  372217.3196  17.920      0.000      177.532        -151.8053  -45541.5924   89538.6341
36300.094    0.1320     0.1197     204532      405672.0000  371330.1763  18.380      0.000      173.853        -153.8533  -46155.9889   89538.6341
36600.143    0.1434     0.1197     206716      405196.0000  373043.1285  18.840      0.000      175.309        -161.1313  -48339.3873   89538.6341
36900.126    0.1363     0.1197     208899      404564.0000  374036.1524  19.300      0.000      175.119        -159.4765  -47842.9605   89538.6341
37200.089    0.1361     0.1197     211086      404060.0000  374774.8441  19.760      0.000      176.794        -159.4848  -47845.4438   89538.6341
37500.108    0.1390     0.1197     213268      403324.0000  374111.0777  20.220      0.000      178.400        -155.0804  -46524.1273   89538.6341
37800.008    0.1452     0.1197     215451      402904.0000  375317.5529  20.680      0.000      175.069        -160.4101  -48123.0317   89538.6341
38100.093    0.1352     0.1197     217639      402788.0000  377062.3715  21.337      0.000      178.503        -161.4596  -48437.8880   89538.6341
38400.074    0.1412     0.1197     219820      401980.0000  375769.4146  21.993      0.000      180.482        -153.7568  -46127.0418   89538.6341
38700.072    0.1411     0.1197     222006      401544.0000  376467.3630  22.650      0.000      179.377        -159.7623  -47928.6815   89538.6341
39000.087    0.1375     0.1197     224189      401484.0000  376811.1402  23.307      0.000      179.970        -157.4253  -47227.5792   89538.6341
39300.093    0.1374     0.1197     226371      400940.0000  377509.2283  23.963      0.000      180.090        -158.6773  -47603.1949   89538.6341
39600.139    0.1415     0.1197     228557      401240.0000  379280.0539  24.620      0.000      179.861        -160.8755  -48262.6380   89538.6341
39900.057    0.1397     0.1197     230742      400796.0000  380474.1806  25.107      0.000      183.086        -160.8237  -48247.1054   89538.6341
40200.082    0.1398     0.1197     232931      400724.0000  381208.5795  25.593      0.000      181.045        -159.3302  -47799.0733   89538.6341
40500.118    0.1377     0.1197     235116      400516.0000  381183.0535  26.080      0.000      184.165        -157.2581  -47177.4182   89538.6341
40800.121    0.1377     0.1197     237302      400212.0000  380759.3882  26.567      0.000      183.072        -155.8962  -46768.8683   89538.6341
41100.086    0.1436     0.1197     239486      399900.0000  380100.9578  27.053      0.000      182.128        -154.7081  -46412.4275   89538.6341
41400.005    0.1390     0.1197     241673      399812.0000  381982.3329  27.540      0.000      181.773        -160.5646  -48169.3705   89538.6341
41700.074    0.1347     0.1197     243860      399944.0000  383672.9416  27.733      0.000      186.192        -161.6706  -48501.1946   89538.6341
42000.129    0.1395     0.1197     246049      400292.0000  385925.6076  27.927      0.000      186.707        -165.4090  -49622.7092   89538.6341
42300.018    0.1361     0.1197     248239      400096.0000  385849.1584  28.120      0.000      188.201        -158.7031  -47610.9243   89538.6341
42600.020    0.1394     0.1197     250426      399396.0000  385065.7038  28.313      0.000      187.281        -156.8316  -47049.4766   89538.6341
42900.109    0.1380     0.1197     252615      399516.0000  384783.9597  28.507      0.000      186.006        -156.5869  -46976.0607   89538.6341
43200.006    0.1357     0.1197     254799      399324.0000  384829.2255  28.700      0.000      185.799        -157.4161  -47224.8255   89538.6341
43500.006    0.1352     0.1197     256987      399112.0000  385241.8770  28.647      0.000      184.726        -158.4057  -47521.7157   89538.6341
43800.005    0.1369     0.1197     259173      399168.0000  386215.0411  28.593      0.000      185.774        -160.4314  -48129.4335   89538.6341
44100.060    0.1417     0.1197     261365      399180.0000  387125.4583  28.540      0.000      186.199        -160.4563  -48136.8775   89538.6341
44400.106    0.1372     0.1197     263556      399108.0000  388109.2417  28.487      0.000      186.777        -161.4549  -48436.4805   89538.6341
44700.010    0.1382     0.1197     265744      399472.0000  388575.8299  28.433      0.000      186.462        -159.3052  -47791.5702   89538.6341
45000.066    0.1316     0.1197     267936      399112.0000  387526.6311  28.380      0.000      186.896        -154.9085  -46472.5580   89538.6341
45300.051    0.1352     0.1197     270122      398808.0000  386359.7570  28.180      0.000      186.346        -155.3488  -46604.6495   89538.6341
45600.053    0.1329     0.1197     272313      399216.0000  389299.2907  27.980      0.000      185.377        -166.9120  -50073.5914   89538.6341
45900.023    0.1332     0.1197     274501      399884.0000  390106.6418  27.780      0.000      187.832        -161.3493  -48404.7921   89538.6341
46200.054    0.1416     0.1197     276694      400152.0000  391514.5711  27.580      0.000      188.265        -164.9622  -49488.6469   89538.6341
46500.088    0.1408     0.1197     278884      399860.0000  390777.3152  27.380      0.000      188.637        -158.0733  -47422.0005   89538.6341
46800.119    0.1396     0.1197     281076      400164.0000  391564.1378  27.180      0.000      187.860        -163.6554  -49096.6139   89538.6341
47100.117    0.1377     0.1197     283266      400084.0000  391523.7590  26.910      0.000      188.377        -161.7216  -48516.4888   89538.6341
47400.104    0.1373     0.1197     285453      399536.0000  389555.5025  26.640      0.000      187.193        -154.7952  -46438.5511   89538.6341
47700.061    0.1399     0.1197     287640      399384.0000  389377.3258  26.370      0.000      185.216        -158.0415  -47412.4603   89538.6341
48000.095    0.1337     0.1197     289828      399744.0000  389650.9567  26.100      0.000      186.158        -160.2000  -48059.9969   89538.6341
48300.013    0.1363     0.1197     292015      399572.0000  388708.5353  25.830      0.000      184.728        -156.2419  -46872.5631   89538.6341
48600.020    0.1380     0.1197     294206      400900.0000  391450.6268  25.560      0.000      184.115        -167.8904  -50367.1230   89538.6341
48900.050    0.1381     0.1197     296396      402024.0000  390930.9269  25.263      0.000      185.697        -157.4421  -47232.6377   89538.6341
49200.067    0.1391     0.1197     298584      402576.0000  390114.2206  24.967      0.000      184.791        -157.9623  -47388.6782   89538.6341
49500.020    0.1353     0.1197     300773      403500.0000  390818.1231  24.670      0.000      184.740        -161.9575  -48587.2502   89538.6341
49800.123    0.1389     0.1197     302962      403732.0000  391050.3575  24.373      0.000      184.418        -160.5852  -48175.5504   89538.6341
50100.021    0.1407     0.1197     305148      404012.0000  390172.2491  24.077      0.000      184.968        -157.0311  -47109.3229   89538.6341
50400.088    0.1354     0.1197     307337      404252.0000  389962.0169  23.780      0.000      184.175        -159.8512  -47955.3640   89538.6341
50700.068    0.1404     0.1197     309525      403904.0000  390592.4350  23.493      0.000      182.616        -161.5278  -48458.3456   89538.6341
51000.026    0.1355     0.1197     311714      404296.0000  390567.3426  23.207      0.000      183.186        -158.5722  -47571.6493   89538.6341
51300.085    0.1374     0.1197     313899      404128.0000  387919.7285  22.920      0.000      183.379        -151.6225  -45486.7393   89538.6341
51600.045    0.1326     0.1197     316084      403940.0000  387911.6573  22.633      0.000      179.101        -158.6244  -47587.3233   89538.6341
51900.062    0.1374     0.1197     318271      404100.0000  389319.5057  22.347      0.000      179.719        -160.6388  -48191.6488   89538.6341
52200.000    0.1343     0.1197     320454      404028.0000  387447.7703  22.060      0.000      180.206        -151.3440  -45403.2090   89538.6341
52500.065    0.1381     0.1197     322642      404456.0000  389296.6207  21.797      0.000      177.758        -163.1290  -48938.6938   89538.6341
52800.085    0.1357     0.1197     324830      405024.0000  389852.4752  21.533      0.000      180.557        -159.3029  -47790.8796   89538.6341
53100.047    0.1342     0.1197     327018      405148.0000  391219.0511  21.270      0.000      180.273        -164.2390  -49271.7019   89538.6341
53400.057    0.1388     0.1197     329207      405780.0000  391880.2633  21.007      0.000      181.717        -161.7561  -48526.8188   89538.6341
53700.115    0.1386     0.1197     331396      405708.0000  391730.8115  20.743      0.000      182.215        -161.1917  -48357.5207   89538.6341
54000.037    0.1408     0.1197     333579      405104.0000  388394.3720  20.480      0.000      180.876        -149.0262  -44707.8554   89538.6341
54300.000    0.1337     0.1197     335762      404832.0000  388184.9204  20.240      0.000      177.385        -158.3638  -47509.1347   89538.6341
54600.044    0.1364     0.1197     337948      405512.0000  389063.6694  20.000      0.000      177.890        -159.7700  -47930.9915   89538.6341
54900.027    0.1327     0.1197     340135      405872.0000  390518.9497  19.760      0.000      177.405        -162.2998  -48689.9480   89538.6341
55200.081    0.1338     0.1197     342327      406952.0000  393584.8264  19.520      0.000      178.181        -167.1510  -50145.3047   89538.6341
55500.101    0.1313     0.1197     344514      407104.0000  393133.7566  19.280      0.000      182.062        -160.0524  -48015.7138   89538.6341
55800.107    0.1366     0.1197     346702      406884.0000  390844.6472  19.040      0.000      179.840        -154.8634  -46459.0162   89538.6341
56100.041    0.1410     0.1197     348887      406996.0000  391182.7623  18.827      0.000      179.014        -161.9521  -48585.6434   89538.6341
56400.130    0.1397     0.1197     351075      407420.0000  392015.6024  18.613      0.000      177.639        -161.4047  -48421.3964   89538.6341
56700.064    0.1371     0.1197     353262      407824.0000  392988.0610  18.400      0.000      179.617        -163.3274  -48998.2249   89538.6341
57000.039    0.1383     0.1197     355451      408332.0000  393688.7725  18.187      0.000      178.125        -162.3603  -48708.0920   89538.6341
57300.115    0.1361     0.1189     357640      408556.0000  391901.7057  17.973      0.000      178.720        -154.6337  -46390.0955   89538.6341
57600.060    0.1350     0.1189     359822      407792.0000  388909.9933  17.760      0.000      175.701        -150.2673  -45080.2042   89538.6341
57900.120    0.1384     0.1189     362007      407780.0000  388924.1562  17.567      0.000      174.508        -158.4874  -47546.2231   89538.6341
58200.063    0.1369     0.1189     364190      408244.0000  391032.5311  17.373      0.000      174.364        -164.0382  -49211.4654   89538.6341
58500.122    0.1437     0.1189     366374      408420.0000  391937.9741  17.180      0.000      175.482        -160.3926  -48117.7923   89538.6341
58800.061    0.1373     0.1189     368559      408580.0000  391109.9372  16.987      0.000      175.774        -155.5642  -46669.2562   89538.6341
59100.114    0.1316     0.1189     370744      408528.0000  390043.1220  16.793      0.000      175.918        -156.1194  -46835.8274   89538.6341
59400.122    0.1369     0.1189     372927      408400.0000  390674.5741  16.600      0.000      174.160        -161.0863  -48325.8973   89538.6341
59700.052    0.1375     0.1189     375114      408940.0000  391641.7438  16.430      0.000      174.212        -161.3684  -48410.5335   89538.6341
60000.045    0.1371     0.1189     377298      408588.0000  389683.8059  16.260      0.000      177.061        -152.9233  -45876.9955   89538.6341
60300.056    0.1372     0.1189     379483      408900.0000  391388.8071  16.090      0.000      172.381        -163.3594  -49007.8122   89538.6341
60600.014    0.1393     0.1189     381670      409732.0000  393135.0639  15.920      0.000      174.290        -162.7412  -48822.3493   89538.6341
60900.038    0.1377     0.1189     383855      409612.0000  392357.8616  15.750      0.000      176.167        -157.7714  -47331.4060   89538.6341
61200.121    0.1432     0.1189     386041      409684.0000  392112.8556  15.580      0.000      173.936        -159.0998  -47729.9284   89538.6341
61500.087    0.1352     0.1189     388222      409824.0000  392166.8801  15.430      0.000      174.433        -158.6067  -47582.0085   89538.6341
61800.084    0.1325     0.1189     390408      410116.0000  393113.0869  15.280      0.000      174.115        -162.4099  -48722.9694   89538.6341
62100.003    0.1406     0.1189     392593      410444.0000  392874.2170  15.130      0.000      174.719        -157.4681  -47240.4373   89538.6341
62400.075    0.1395     0.1189     394782      410876.0000  395713.0945  14.980      0.000      173.584        -168.8887  -50666.6010   89538.6341
62700.023    0.1380     0.1189     396970      411064.0000  394932.3712  14.830      0.000      174.751        -156.8260  -47047.8102   89538.6341
63000.062    0.1384     0.1189     399154      410496.0000  392075.7028  14.680      0.000      174.679        -151.5513  -45465.4013   89538.6341
63300.035    0.1408     0.1189     401337      410276.0000  390937.4174  14.540      0.000      173.068        -155.0698  -46520.9365   89538.6341
63600.015    0.1326     0.1189     403521      410760.0000  392321.8878  14.400      0.000      170.755        -161.7121  -48513.6368   89538.6341
63900.030    0.1326     0.1189     405707      411436.0000  394575.3145  14.260      0.000      171.991        -164.8850  -49465.5000   89538.6341
64200.024    0.1374     0.1189     407894      411900.0000  394810.0520  14.120      0.000      172.999        -158.4244  -47527.3329   89538.6341
64500.031    0.1378     0.1189     410080      412304.0000  394371.0188  13.980      0.000      173.266        -158.2115  -47463.4492   89538.6341
64800.063    0.1409     0.1189     412266      412296.0000  394602.7126  13.840      0.000      173.713        -159.9151  -47974.5397   89538.6341
```
