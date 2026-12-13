# Turing diagnostics: diag_d3lat1

2026-12-13T11:30:25Z on compute-2-02.int.turing.wpi.edu, job 2779027, repo ac863861d0

## disk and quota

```
$ df -h /home/mgeldokla /home/mgeldokla/scratch /home/mgeldokla/scratch/lisflood
Filesystem                                                                                                                                                        Size  Used Avail Use% Mounted on
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/home/1c0b431a-0173-438f-85b5-1dfe3ac805cc     1.8P  1.2P  600T  67% /home
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  600T  67% /scratch
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  600T  67% /scratch
$ readlink -f /home/mgeldokla/scratch
/scratch/mgeldokla
$ quota -s
timeout: failed to run command 'quota': Permission denied
$ bash -c du -sh /home/mgeldokla/scratch/lisflood/* 2>/dev/null | sort -h | tail -n 50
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
57G	/home/mgeldokla/scratch/lisflood/statewide_v1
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
short* up 1-00:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
short* up 1-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
short* up 1-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
short* up 1-00:00:00 30 (null) 64+ 512000+
short* up 1-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
short* up 1-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
short* up 1-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
short* up 1-00:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
long up 7-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
long up 7-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
long up 7-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
long up 7-00:00:00 30 (null) 64+ 512000+
long up 7-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
long up 7-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
long up 7-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
quick up 12:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
quick up 12:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
quick up 12:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
quick up 12:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
quick up 12:00:00 30 (null) 64+ 512000+
quick up 12:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
quick up 12:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
quick up 12:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
quick up 12:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
research up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
research up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
research up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
research up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
research up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
research up infinite 24 (null) 64+ 512000+
research up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
scavenger up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
scavenger up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
scavenger up infinite 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
scavenger up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
scavenger up infinite 31 (null) 64+ 512000+
scavenger up infinite 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
scavenger up infinite 8 gpu:A30:4(S:0-1),gpumem:no_consume:24G 96 244140
scavenger up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
scavenger up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
scavenger up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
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
2779028_0 q_open1_smoke long RUNNING 0:56 8:00:00 compute-2-03 N/A
2779026 flood_queue short PENDING 0:00 20:00 (BeginTime) N/A
2779029 q_open1_smoke_diag short PENDING 0:00 30:00 (Dependency) N/A
2779027 q_diag_d3lat1 short RUNNING 0:56 30:00 compute-2-02 N/A
array tasks expanded: 4, job records: 4
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2779026 short     mgeldokl      61005          0          0      60000          5       1000
        2779029 short     mgeldokl      61005          0          0      60000          5       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G down*
      1 gpu-4-12 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G allocated
      1 gpu-4-14 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G down*
      2 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G mixed-
      7 aswin-02 EPYC-7543 (null) reserved
      1 compute-2-01 EPYC-7543,AMD (null) allocated
      7 compute-2-02 EPYC-7543,AMD (null) mixed
      2 compute-3-04 EPYC-9654,AMD (null) allocated
      6 compute-3-01 EPYC-9654,AMD (null) mixed
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G idle
      2 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G mixed-
      2 compute-4-03 Intel,6767P (null) allocated
      5 compute-4-01 Intel,6767P (null) mixed
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G reserved
      1 gpu-5-28 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G allocated
      1 gpu-5-24 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G drained
     10 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed
      1 gpu-6-17 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G drained
      1 gpu-6-11 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G idle
     18 gpu-6-01 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed
      1 gpu-3-01 V100 gpu:V100:10(S:0-1),gpumem:no_consume:32G drained
      1 $ sinfo -N -p short -o %N %f %G %T --noheader
$ squeue -p short -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2413510 ttjokro 174052 N/A DependencyNeverSatisfied
2589697 zhuang5 159244 N/A Dependency
2210407 zhuang5 159244 N/A DependencyNeverSatisfied
2210346 zhuang5 159244 N/A DependencyNeverSatisfied
2422034 bluitel 145384 N/A DependencyNeverSatisfied
2684774 vajagadeesh 125367 N/A DependencyNeverSatisfied
2691966 vajagadeesh 118800 N/A DependencyNeverSatisfied
2692331 vajagadeesh 118560 N/A DependencyNeverSatisfied
2694798 vajagadeesh 116891 N/A DependencyNeverSatisfied
2426714 aakarande 107227 N/A DependencyNeverSatisfied
2426715 aakarande 107225 N/A Dependency
2426647 aakarande 107225 N/A DependencyNeverSatisfied
2618870 oiguest 90683 gres/gpu:1 Dependency
2618869 oiguest 90683 gres/gpu:1 Dependency
2618868 oiguest 90683 gres/gpu:1 Dependency
2618867 oiguest 90683 gres/gpu:1 Dependency
2618866 oiguest 90683 gres/gpu:1 DependencyNeverSatisfied
2725681_[0-19] adfield 86982 gres/gpu:A100:1 DependencyNeverSatisfied
2725682 adfield 86982 N/A DependencyNeverSatisfied
2768830 mttimko 78359 N/A Dependency
2768827 mttimko 78359 N/A Dependency
2735815_5 egsmith 70904 gres/gpu:1 Dependency
2735815_4 egsmith 70904 gres/gpu:1 Dependency
2735815_3 egsmith 70904 gres/gpu:1 Dependency
2735815_2 egsmith 70904 gres/gpu:1 Dependency
2735815_1 egsmith 70904 gres/gpu:1 Dependency
2735815_0 egsmith 70904 gres/gpu:1 Dependency
2735814_[0-5%2] egsmith 70904 gres/gpu:1 Dependency
2735813_[0-5%6] egsmith 70904 gres/gpu:1 Dependency
2735812_[0-5%6] egsmith 70904 gres/gpu:1 Dependency
2778061_10 mttimko 67606 N/A QOSMaxCpuPerUserLimit
2778061_2 mttimko 67606 N/A QOSMaxCpuPerUserLimit
2778061_6 mttimko 67605 N/A QOSMaxCpuPerUserLimit
2778061_5 mttimko 67605 N/A QOSMaxCpuPerUserLimit
2778061_4 mttimko 67605 N/A QOSMaxCpuPerUserLimit
2778061_3 mttimko 67605 N/A QOSMaxCpuPerUserLimit
2778061_7 mttimko 67604 N/A QOSMaxCpuPerUserLimit
2778062_[8-21%8] mttimko 66908 N/A None
2670686_5 rvwani 65188 gres/gpu:4 Resources
2596010_11 rvwani 63407 gres/gpu:4 Priority
2778954 yzhao19 61322 gres/gpu:H200:1 Priority
2778955 yzhao19 61322 gres/gpu:H200:1 Priority
2778956 yzhao19 61321 N/A Dependency
2779026 mgeldokla 61005 N/A BeginTime
2779029 mgeldokla 61005 N/A Dependency
2778528_[1] ypei 59607 N/A Dependency
2774269_[0-5%6] egsmith 56956 gres/gpu:1 Dependency
2774268_[0-5%6] egsmith 56956 gres/gpu:1 Dependency
2775072 egsmith 54670 gres/gpu:1 Dependency
2775071 egsmith 54670 gres/gpu:1 Dependency
2775070 egsmith 54670 gres/gpu:1 Dependency
2775069 egsmith 54670 gres/gpu:1 Dependency
2775066 egsmith 54670 gres/gpu:1 Dependency
2775065 egsmith 54670 gres/gpu:1 Dependency
2775064 egsmith 54670 gres/gpu:1 Dependency
2775063 egsmith 54670 gres/gpu:1 Dependency
2777741 rsaadatifard 47861 gres/gpu:4 None
2777742 rsaadatifard 47861 gres/gpu:4 None
2777743 rsaadatifard 47861 gres/gpu:4 None
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2768836 mttimko 87356 N/A Dependency
2778819 mttimko 74807 N/A BeginTime
2755315 egsmith 72970 gres/gpu:V100:1 ReqNodeNotAvail, UnavailableNodes:gpu-4-14,whitehill-0-02
2734654 qli7 37913 gres/gpu:H200:1 Nodes required for job are DOWN, DRAINED or reserved for jobs in higher priority partitions
2776548 qli7 17462 gres/gpu:H200:1 Priority
2776547 qli7 17461 gres/gpu:H200:1 Priority
2776546 qli7 17460 gres/gpu:H200:1 Priority
2778864 dsingh1 15044 gres/gpu:1,gres/gpumem:44G Dependency
2751495 dsingh1 13900 N/A Dependency
2751494_[10-11] dsingh1 4900 gres/gpu:1,gres/gpumem:24G QOSMaxGRESPerUser
2777864 dsingh1 1 gres/gpu:1,gres/gpumem:16G QOSMaxGRESPerUser
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
     19 N/A gpu-5-28
     11 N/A gpu-5-25
     10 N/A gpu-5-27
     10 N/A compute-4-08
      9 N/A gpu-5-41
      8 N/A compute-3-07
      8 N/A compute-3-06
      8 N/A compute-3-04
      8 N/A compute-2-05
      7 N/A gpu-5-42
      7 N/A gpu-5-22
      7 N/A compute-4-06
      7 N/A compute-4-02
      7 N/A compute-2-07
      7 N/A compute-2-02
      7 N/A compute-2-01
      6 N/A gpu-5-43
      5 N/A compute-2-08
      5 N/A compute-2-06
      5 N/A compute-2-04
      5 N/A compute-2-03
      4 gres/gpu:1 gpu-5-41
      4 N/A compute-4-05
      3 gres/gpu:1 gpu-5-25
      3 gres/gpu:1 gpu-5-22
      3 gres/gpu:1 gpu-5-21
      3 N/A compute-3-08
      3 N/A compute-3-05
      3 N/A compute-3-03
      3 N/A compute-3-02
$ sinfo -p short -N -o %N %G %C %T --noheader
aswin-02 (null) 0/64/0/64 reserved
aswin-03 (null) 0/64/0/64 reserved
aswin-04 (null) 0/64/0/64 reserved
aswin-05 (null) 0/64/0/64 reserved
aswin-06 (null) 0/64/0/64 reserved
aswin-07 (null) 0/64/0/64 reserved
aswin-08 (null) 0/64/0/64 reserved
compute-2-01 (null) 64/0/0/64 allocated
compute-2-02 (null) 63/1/0/64 mixed
compute-2-03 (null) 56/8/0/64 mixed
compute-2-04 (null) 40/24/0/64 mixed
compute-2-05 (null) 57/7/0/64 mixed
compute-2-06 (null) 55/9/0/64 mixed
compute-2-07 (null) 52/12/0/64 mixed
compute-2-08 (null) 51/13/0/64 mixed
compute-3-01 (null) 177/15/0/192 mixed
compute-3-02 (null) 176/16/0/192 mixed
compute-3-03 (null) 184/8/0/192 mixed
compute-3-04 (null) 192/0/0/192 allocated
compute-3-05 (null) 177/15/0/192 mixed
compute-3-06 (null) 192/0/0/192 allocated
compute-3-07 (null) 176/16/0/192 mixed
compute-3-08 (null) 186/6/0/192 mixed
compute-4-01 (null) 104/24/0/128 mixed
compute-4-02 (null) 124/4/0/128 mixed
compute-4-03 (null) 128/0/0/128 allocated
compute-4-05 (null) 88/40/0/128 mixed
compute-4-06 (null) 123/5/0/128 mixed
compute-4-07 (null) 128/0/0/128 allocated
compute-4-08 (null) 82/46/0/128 mixed
gpu-3-01 gpu:V100:10(S:0-1),gpumem:no_consume:32G 0/0/80/80 drained
gpu-4-11 gpu:A100:4,gpumem:no_consume:80G 57/7/0/64 mixed-
gpu-4-12 gpu:A100:4,gpumem:no_consume:80G 64/0/0/64 allocated
gpu-4-14 gpu:A100:4,gpumem:no_consume:80G 0/0/64/64 down*
gpu-4-15 gpu:A100:4,gpumem:no_consume:80G 56/8/0/64 mixed-
gpu-5-11 gpu:H100:4(S:0-1),gpumem:no_consume:80G 0/128/0/128 idle
gpu-5-21 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 42/54/0/96 mixed
gpu-5-22 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 62/34/0/96 mixed
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 80/16/0/96 mixed
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 drained
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 92/4/0/96 mixed
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 40/56/0/96 mixed
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 76/20/0/96 mixed
gpu-5-28 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96/0/0/96 allocated
gpu-5-31 gpu:H200:8(S:0-1),gpumem:no_consume:141G 32/96/0/128 mixed-
gpu-5-32 gpu:H200:8(S:0-1),gpumem:no_consume:141G 32/96/0/128 mixed-
gpu-5-41 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 76/20/0/96 mixed
gpu-5-42 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 62/34/0/96 mixed
gpu-5-43 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 32/64/0/96 mixed
gpu-5-44 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 40/56/0/96 mixed
gpu-6-01 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed
gpu-6-02 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-03 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed
gpu-6-04 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed
gpu-6-05 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 4/92/0/96 mixed
gpu-6-06 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 2/94/0/96 mixed
gpu-6-07 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 4/92/0/96 mixed
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 2/94/0/96 mixed
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/96/0/96 idle
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-14 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-15 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 drained
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 4/92/0/96 mixed
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 0/96/0/96 reserved
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 0/0/112/112 down*
```

## sacct 2778874,2778875,2778311,2778312

```
$ sacct -P -j 2778874,2778875,2778311,2778312 --format=JobID,JobName%30,Partition,State,ExitCode,Submit,Start,End,Elapsed,MaxRSS,ReqMem,AllocTRES%60,NodeList
JobID|JobName|Partition|State|ExitCode|Submit|Start|End|Elapsed|MaxRSS|ReqMem|AllocTRES|NodeList
2778311_0|q_fcd3_forecast_d3_2026121300|short|COMPLETED|0:0|2026-12-13T01:54:19|2026-12-13T01:54:44|2026-12-13T02:30:29|00:35:45||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778311_0.batch|batch||COMPLETED|0:0|2026-12-13T01:54:44|2026-12-13T01:54:44|2026-12-13T02:30:29|00:35:45|73846672K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778311_1|q_fcd3_forecast_d3_2026121300|short|COMPLETED|0:0|2026-12-13T01:54:19|2026-12-13T01:54:44|2026-12-13T02:30:00|00:35:16||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778311_1.batch|batch||COMPLETED|0:0|2026-12-13T01:54:44|2026-12-13T01:54:44|2026-12-13T02:30:00|00:35:16|71009428K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778311_2|q_fcd3_forecast_d3_2026121300|short|COMPLETED|0:0|2026-12-13T01:54:19|2026-12-13T01:54:44|2026-12-13T02:30:23|00:35:39||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778311_2.batch|batch||COMPLETED|0:0|2026-12-13T01:54:44|2026-12-13T01:54:44|2026-12-13T02:30:23|00:35:39|73230588K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778311_3|q_fcd3_forecast_d3_2026121300|short|COMPLETED|0:0|2026-12-13T01:54:19|2026-12-13T01:54:44|2026-12-13T02:29:55|00:35:11||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778311_3.batch|batch||COMPLETED|0:0|2026-12-13T01:54:44|2026-12-13T01:54:44|2026-12-13T02:29:55|00:35:11|71840816K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778311_4|q_fcd3_forecast_d3_2026121300|short|COMPLETED|0:0|2026-12-13T01:54:19|2026-12-13T02:30:12|2026-12-13T03:05:09|00:34:57||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778311_4.batch|batch||COMPLETED|0:0|2026-12-13T02:30:12|2026-12-13T02:30:12|2026-12-13T03:05:09|00:34:57|71256484K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778311_5|q_fcd3_forecast_d3_2026121300|short|COMPLETED|0:0|2026-12-13T01:54:19|2026-12-13T02:30:12|2026-12-13T03:05:10|00:34:58||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778311_5.batch|batch||COMPLETED|0:0|2026-12-13T02:30:12|2026-12-13T02:30:12|2026-12-13T03:05:10|00:34:58|71656048K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778311_6|q_fcd3_forecast_d3_2026121300|short|COMPLETED|0:0|2026-12-13T01:54:19|2026-12-13T02:30:42|2026-12-13T03:06:07|00:35:25||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778311_6.batch|batch||COMPLETED|0:0|2026-12-13T02:30:42|2026-12-13T02:30:42|2026-12-13T03:06:07|00:35:25|75006044K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778311_7|q_fcd3_forecast_d3_2026121300|short|COMPLETED|0:0|2026-12-13T01:54:19|2026-12-13T02:30:42|2026-12-13T03:05:58|00:35:16||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778311_7.batch|batch||COMPLETED|0:0|2026-12-13T02:30:42|2026-12-13T02:30:42|2026-12-13T03:05:58|00:35:16|72791272K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778312_0|q_fcd3_forecast_d3_2026121300_post|short|COMPLETED|0:0|2026-12-13T01:54:19|2026-12-13T02:30:42|2026-12-13T04:15:12|01:44:30||160G|billing=8,cpu=8,mem=160G,node=1|compute-3-05
2778312_0.batch|batch||COMPLETED|0:0|2026-12-13T02:30:42|2026-12-13T02:30:42|2026-12-13T04:15:12|01:44:30|43554840K||cpu=8,mem=160G,node=1|compute-3-05
2778312_1|q_fcd3_forecast_d3_2026121300_post|short|COMPLETED|0:0|2026-12-13T01:54:19|2026-12-13T02:30:12|2026-12-13T04:25:53|01:55:41||160G|billing=8,cpu=8,mem=160G,node=1|compute-2-03
2778312_1.batch|batch||COMPLETED|0:0|2026-12-13T02:30:12|2026-12-13T02:30:12|2026-12-13T04:25:53|01:55:41|45609820K||cpu=8,mem=160G,node=1|compute-2-03
2778312_2|q_fcd3_forecast_d3_2026121300_post|short|COMPLETED|0:0|2026-12-13T01:54:19|2026-12-13T02:30:42|2026-12-13T04:08:32|01:37:50||160G|billing=8,cpu=8,mem=160G,node=1|compute-3-02
2778312_2.batch|batch||COMPLETED|0:0|2026-12-13T02:30:42|2026-12-13T02:30:42|2026-12-13T04:08:32|01:37:50|49216456K||cpu=8,mem=160G,node=1|compute-3-02
2778312_3|q_fcd3_forecast_d3_2026121300_post|short|COMPLETED|0:0|2026-12-13T01:54:19|2026-12-13T02:30:12|2026-12-13T04:28:15|01:58:03||160G|billing=8,cpu=8,mem=160G,node=1|compute-2-07
2778312_3.batch|batch||COMPLETED|0:0|2026-12-13T02:30:12|2026-12-13T02:30:12|2026-12-13T04:28:15|01:58:03|45606384K||cpu=8,mem=160G,node=1|compute-2-07
2778312_4|q_fcd3_forecast_d3_2026121300_post|short|COMPLETED|0:0|2026-12-13T01:54:19|2026-12-13T03:05:34|2026-12-13T05:02:27|01:56:53||160G|billing=8,cpu=8,mem=160G,node=1|compute-2-08
2778312_4.batch|batch||COMPLETED|0:0|2026-12-13T03:05:34|2026-12-13T03:05:34|2026-12-13T05:02:27|01:56:53|45657536K||cpu=8,mem=160G,node=1|compute-2-08
2778312_5|q_fcd3_forecast_d3_2026121300_post|short|COMPLETED|0:0|2026-12-13T01:54:19|2026-12-13T03:05:34|2026-12-13T04:43:40|01:38:06||160G|billing=8,cpu=8,mem=160G,node=1|compute-3-02
2778312_5.batch|batch||COMPLETED|0:0|2026-12-13T03:05:34|2026-12-13T03:05:34|2026-12-13T04:43:40|01:38:06|48654576K||cpu=8,mem=160G,node=1|compute-3-02
2778312_6|q_fcd3_forecast_d3_2026121300_post|short|COMPLETED|0:0|2026-12-13T01:54:19|2026-12-13T03:06:34|2026-12-13T04:39:28|01:32:54||160G|billing=8,cpu=8,mem=160G,node=1|compute-4-05
2778312_6.batch|batch||COMPLETED|0:0|2026-12-13T03:06:34|2026-12-13T03:06:34|2026-12-13T04:39:28|01:32:54|45114272K||cpu=8,mem=160G,node=1|compute-4-05
2778312_7|q_fcd3_forecast_d3_2026121300_post|short|COMPLETED|0:0|2026-12-13T01:54:19|2026-12-13T03:06:04|2026-12-13T04:41:58|01:35:54||160G|billing=8,cpu=8,mem=160G,node=1|compute-3-01
2778312_7.batch|batch||COMPLETED|0:0|2026-12-13T03:06:04|2026-12-13T03:06:04|2026-12-13T04:41:58|01:35:54|45593380K||cpu=8,mem=160G,node=1|compute-3-01
2778874_0|q_fcd3_forecast_d3_2026121306|short|COMPLETED|0:0|2026-12-13T07:58:03|2026-12-13T08:10:07|2026-12-13T08:45:08|00:35:01||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778874_0.batch|batch||COMPLETED|0:0|2026-12-13T08:10:07|2026-12-13T08:10:07|2026-12-13T08:45:08|00:35:01|82119388K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778874_1|q_fcd3_forecast_d3_2026121306|short|COMPLETED|0:0|2026-12-13T07:58:03|2026-12-13T08:10:07|2026-12-13T08:45:17|00:35:10||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778874_1.batch|batch||COMPLETED|0:0|2026-12-13T08:10:07|2026-12-13T08:10:07|2026-12-13T08:45:17|00:35:10|82209524K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778874_2|q_fcd3_forecast_d3_2026121306|short|COMPLETED|0:0|2026-12-13T07:58:03|2026-12-13T08:17:13|2026-12-13T08:54:16|00:37:03||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-31
2778874_2.batch|batch||COMPLETED|0:0|2026-12-13T08:17:13|2026-12-13T08:17:13|2026-12-13T08:54:16|00:37:03|100643272K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-31
2778874_3|q_fcd3_forecast_d3_2026121306|short|COMPLETED|0:0|2026-12-13T07:58:03|2026-12-13T08:45:32|2026-12-13T09:20:55|00:35:23||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778874_3.batch|batch||COMPLETED|0:0|2026-12-13T08:45:32|2026-12-13T08:45:32|2026-12-13T09:20:55|00:35:23|71163692K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778874_4|q_fcd3_forecast_d3_2026121306|short|COMPLETED|0:0|2026-12-13T07:58:03|2026-12-13T08:45:32|2026-12-13T09:20:34|00:35:02||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778874_4.batch|batch||COMPLETED|0:0|2026-12-13T08:45:32|2026-12-13T08:45:32|2026-12-13T09:20:34|00:35:02|70825412K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778874_5|q_fcd3_forecast_d3_2026121306|short|COMPLETED|0:0|2026-12-13T07:58:03|2026-12-13T08:49:35|2026-12-13T09:24:18|00:34:43||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778874_5.batch|batch||COMPLETED|0:0|2026-12-13T08:49:35|2026-12-13T08:49:35|2026-12-13T09:24:18|00:34:43|82332340K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778874_6|q_fcd3_forecast_d3_2026121306|short|COMPLETED|0:0|2026-12-13T07:58:03|2026-12-13T08:49:35|2026-12-13T09:24:27|00:34:52||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778874_6.batch|batch||COMPLETED|0:0|2026-12-13T08:49:35|2026-12-13T08:49:35|2026-12-13T09:24:27|00:34:52|82041884K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2778874_7|q_fcd3_forecast_d3_2026121306|short|COMPLETED|0:0|2026-12-13T07:58:03|2026-12-13T08:54:38|2026-12-13T09:31:16|00:36:38||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-31
2778874_7.batch|batch||COMPLETED|0:0|2026-12-13T08:54:38|2026-12-13T08:54:38|2026-12-13T09:31:16|00:36:38|100643208K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-31
2778875_0|q_fcd3_forecast_d3_2026121306_post|short|COMPLETED|0:0|2026-12-13T07:58:03|2026-12-13T08:45:32|2026-12-13T10:46:58|02:01:26||160G|billing=8,cpu=8,mem=160G,node=1|compute-2-07
2778875_0.batch|batch||COMPLETED|0:0|2026-12-13T08:45:32|2026-12-13T08:45:32|2026-12-13T10:46:58|02:01:26|45126084K||cpu=8,mem=160G,node=1|compute-2-07
2778875_1|q_fcd3_forecast_d3_2026121306_post|short|COMPLETED|0:0|2026-12-13T07:58:03|2026-12-13T08:45:32|2026-12-13T10:34:09|01:48:37||160G|billing=8,cpu=8,mem=160G,node=1|compute-2-06
2778875_1.batch|batch||COMPLETED|0:0|2026-12-13T08:45:32|2026-12-13T08:45:32|2026-12-13T10:34:09|01:48:37|45616704K||cpu=8,mem=160G,node=1|compute-2-06
2778875_2|q_fcd3_forecast_d3_2026121306_post|short|COMPLETED|0:0|2026-12-13T07:58:03|2026-12-13T08:54:38|2026-12-13T10:38:06|01:43:28||160G|billing=8,cpu=8,mem=160G,node=1|compute-2-08
2778875_2.batch|batch||COMPLETED|0:0|2026-12-13T08:54:38|2026-12-13T08:54:38|2026-12-13T10:38:06|01:43:28|48844556K||cpu=8,mem=160G,node=1|compute-2-08
2778875_3|q_fcd3_forecast_d3_2026121306_post|short|COMPLETED|0:0|2026-12-13T07:58:03|2026-12-13T09:21:27|2026-12-13T11:10:55|01:49:28||160G|billing=8,cpu=8,mem=160G,node=1|compute-2-04
2778875_3.batch|batch||COMPLETED|0:0|2026-12-13T09:21:27|2026-12-13T09:21:27|2026-12-13T11:10:55|01:49:28|44882572K||cpu=8,mem=160G,node=1|compute-2-04
2778875_4|q_fcd3_forecast_d3_2026121306_post|short|COMPLETED|0:0|2026-12-13T07:58:03|2026-12-13T09:20:57|2026-12-13T11:09:50|01:48:53||160G|billing=8,cpu=8,mem=160G,node=1|compute-2-04
2778875_4.batch|batch||COMPLETED|0:0|2026-12-13T09:20:57|2026-12-13T09:20:57|2026-12-13T11:09:50|01:48:53|45595760K||cpu=8,mem=160G,node=1|compute-2-04
2778875_5|q_fcd3_forecast_d3_2026121306_post|short|COMPLETED|0:0|2026-12-13T07:58:03|2026-12-13T09:24:29|2026-12-13T11:19:55|01:55:26||160G|billing=8,cpu=8,mem=160G,node=1|compute-2-03
2778875_5.batch|batch||COMPLETED|0:0|2026-12-13T09:24:29|2026-12-13T09:24:29|2026-12-13T11:19:55|01:55:26|45598284K||cpu=8,mem=160G,node=1|compute-2-03
2778875_6|q_fcd3_forecast_d3_2026121306_post|short|COMPLETED|0:0|2026-12-13T07:58:03|2026-12-13T09:25:00|2026-12-13T11:12:24|01:47:24||160G|billing=8,cpu=8,mem=160G,node=1|compute-2-03
2778875_6.batch|batch||COMPLETED|0:0|2026-12-13T09:25:00|2026-12-13T09:25:00|2026-12-13T11:12:24|01:47:24|44873128K||cpu=8,mem=160G,node=1|compute-2-03
2778875_7|q_fcd3_forecast_d3_2026121306_post|short|COMPLETED|0:0|2026-12-13T07:58:03|2026-12-13T09:31:34|2026-12-13T11:06:34|01:35:00||160G|billing=8,cpu=8,mem=160G,node=1|compute-3-05
2778875_7.batch|batch||COMPLETED|0:0|2026-12-13T09:31:34|2026-12-13T09:31:34|2026-12-13T11:06:34|01:35:00|49380048K||cpu=8,mem=160G,node=1|compute-3-05
```

## tail $LF_WORK/fcd3_forecast_d3_2026121306/m0/w9.txt

```
$ tail -n 200 /home/mgeldokla/scratch/lisflood/fcd3_forecast_d3_2026121306/m0/w9.txt
08:45:39 w9 LISFLOOD-FP benchmark: forecast_fcd3_forecast_d3_2026121306_m0 box (128000.0, 856000.0, 206000.0, 946000.0) res 20.0 m, 48 h from 2026-12-13T06:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
08:45:39 built /home/mgeldokla/scratch/lisflood/build_cuda/lisflood (CUDA True) in 0s
08:45:39 LF_STAGE=post: probe result from the solve stage, solver not run
08:45:40 elevation: 30 tiles of 10 m
08:45:45 edges (raw DEM at RES): N: nan 0, z 28.3..553.8, median 286.5, >1 m below inner 786 | S: nan 0, z 26.4..342.4, median 161.1, >1 m below inner 620 | W: nan 0, z 83.5..357.3, median 214.7, >1 m below inner 1149 | E: nan 0, z 27.8..133.5, median 59.9, >1 m below inner 677
08:45:45 row 0 (north edge) every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 177.2 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.9 357.4 330.1 310.6 317.1 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.9 330.2 334.8 335.8 342.9 358.7 3
08:45:45 row 1 every 20th cell: 134.5 133.0 134.4 144.3 140.4 161.1 216.2 223.8 177.6 178.8 179.5 202.3 251.3 268.0 306.9 292.7 261.7 259.5 271.6 283.5 326.2 336.0 342.6 305.7 316.5 313.3 289.9 292.4 348.4 385.3 405.7 339.1 342.4 361.3 362.1 390.1 383.1 367.7 352.9 357.5 327.9 309.8 315.1 340.0 319.7 312.8 332.6 336.3 324.8 353.6 318.8 314.9 333.0 323.2 331.1 335.0 336.4 342.5 356.6 320.0 308.7 31
08:45:45 grid 4500 x 3900 = 17.55 M cells at 20 m; sea 0.0%
08:45:48 NLCD impervious: 30/30 tiles, mean 8.1% paved
08:45:49 channels: 921,400 cells burnt, mean 0.15 m (volume-equivalent)
08:45:50 crossings: 10736 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 3467 notches joined to their outlet (6854 cells)
08:46:31 LF_CHAN_ENFORCE=1: 186,378 of 959,683 channel cells lowered (mean 0.63 m, max 9.97 m, cap 10.0 m), 450 corner steps closed
08:47:06 depressions (4-connected): 380,212 cells carved (mean 0.29 m, max 4.0 m), 1298 basins deeper than the cap kept, 36s
08:47:07 LF_LOSS=cn: AMC II, mean CN 59.4 (HSG A-D + NLCD impervious)
08:47:26 HRRR 2026-12-13 06z: forecast hours 1-48 (cycle horizon 48 h), 0 dry drain-down hours; window {'rows': [751, 789], 'cols': [1576, 1611], 'shape': (38, 35), 'neighbourhood': '20,90', 'volume_preserving': False}
08:47:26 rain: max 39 mm, mean 28 mm over 48 h; missing []
08:47:38 effective rain (CN) mean 2 mm of 28 mm (8%)
08:47:38 edges (model DEM): N: nan 0, z 26.1..553.8, median 286.4, >1 m below inner 778 | S: nan 0, z 25.1..342.4, median 161.1, >1 m below inner 617 | W: nan 0, z 82.0..357.3, median 214.7, >1 m below inner 1145 | E: nan 0, z 25.6..133.5, median 59.9, >1 m below inner 681
08:47:38 model row 0 every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 176.9 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.1 357.4 330.1 310.6 317.0 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.6 330.2 334.8 335.8 342.9 358.7 320.7 30
08:47:38 edge flags: sea N/S/W/E 0/0/0/0, chan 192/212/217/367, water 192/424/202/470, rain total row 0 mean 1 mm vs box 2 mm
08:47:42 Manning n: channel/water 0.035, land mean 0.082
08:47:46 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 2.22 -> 1.07 mm (48% kept); solver infiltration off
08:48:05 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 172800 | initial_tstep 1 | massint 300 | saveint 300 | fpfric 0.08 | acceleration | cuda | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput
08:48:05 LF_STAGE=post: solver results of the solve stage (1962s)
08:48:05 CUDA: t = 0 snapshot replaced by the start file (the initial state), as the CPU build writes it
09:22:03 peak wet (hmax >= 10 cm, land) 4.9 km2; largest snapshot wet area 1.9 km2; 577 snapshots
09:22:03 flux files scaled by 20 (unit-width q from the CUDA solver -> m3/s)
10:18:54 fluxes: 577 snapshots read in 3411s; gauge peak flow 
10:21:22 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121306_m0/out
```

## tail $LF_WORK/fcd3_forecast_d3_2026121306/m0/times

```
$ tail -n 200 /home/mgeldokla/scratch/lisflood/fcd3_forecast_d3_2026121306/m0/times
start=2026-12-13T08:10:15Z
member=2026-12-13T06Z
solved=2026-12-13T08:45:08Z
post_w9=2026-12-13T10:21:23Z
finish=2026-12-13T10:40:15Z
```
