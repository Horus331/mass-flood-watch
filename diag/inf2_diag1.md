# Turing diagnostics: inf2_diag1

2026-12-13T05:27:00Z on compute-2-02.int.turing.wpi.edu, job 2778712, repo 3900b444af

## disk and quota

```
$ df -h /home/mgeldokla /home/mgeldokla/scratch /home/mgeldokla/scratch/lisflood
Filesystem                                                                                                                                                        Size  Used Avail Use% Mounted on
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/home/1c0b431a-0173-438f-85b5-1dfe3ac805cc     1.8P  1.2P  601T  67% /home
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  601T  67% /scratch
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  601T  67% /scratch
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
8.6T	/home/mgeldokla/scratch/lisflood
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
short* up 1-00:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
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
quick up 12:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
quick up 12:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
quick up 12:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
quick up 12:00:00 30 (null) 64+ 512000+
quick up 12:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
quick up 12:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
quick up 12:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
quick up 12:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
research up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
research up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
research up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
research up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
research up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
research up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
research up infinite 24 (null) 64+ 512000+
scavenger up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
scavenger up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
scavenger up infinite 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
scavenger up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
scavenger up infinite 31 (null) 64+ 512000+
scavenger up infinite 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
scavenger up infinite 8 gpu:A30:4(S:0-1),gpumem:no_consume:24G 96 244140
scavenger up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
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
2778663_23 q_inf2_runs long RUNNING 11:46 8:00:00 gpu-5-26 N/A
2778663_1 q_inf2_runs long RUNNING 30:57 8:00:00 compute-2-03 N/A
2778664 q_inf2_collect short PENDING 0:00 1:00:00 (Dependency) N/A
2778711 flood_queue short PENDING 0:00 20:00 (BeginTime) N/A
2778712 q_inf2_diag1 short RUNNING 0:39 30:00 compute-2-02 N/A
array tasks expanded: 5, job records: 5
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2778664 short     mgeldokl      61159          0        154      60000          5       1000
        2778711 short     mgeldokl      61009          0          5      60000          5       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G down*
      1 gpu-4-14 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G down*
      3 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G mixed-
      7 aswin-02 EPYC-7543 (null) reserved
      1 compute-2-01 EPYC-7543,AMD (null) allocated
      7 compute-2-02 EPYC-7543,AMD (null) mixed
      2 compute-3-04 EPYC-9654,AMD (null) allocated
      6 compute-3-01 EPYC-9654,AMD (null) mixed-
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G mixed
      2 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G mixed-
      3 compute-4-01 Intel,6767P (null) allocated
      4 compute-4-02 Intel,6767P (null) mixed
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G reserved
      1 gpu-5-41 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G allocated
      1 gpu-5-24 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G drained
     10 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed
      1 gpu-6-17 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G drained
     19 gpu-6-01 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed
      1 gpu-3-01 V100 gpu:V100:10(S:0-1),gpumem:no_consume:32G drained
      1 $ sinfo -N -p short -o %N %f %G %T --noheader
$ squeue -p short -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2413510 ttjokro 174052 N/A DependencyNeverSatisfied
2589697 zhuang5 159244 N/A Dependency
2210407 zhuang5 159244 N/A DependencyNeverSatisfied
2210346 zhuang5 159244 N/A DependencyNeverSatisfied
2422034 bluitel 145384 N/A DependencyNeverSatisfied
2684774 vajagadeesh 123265 N/A DependencyNeverSatisfied
2691966 vajagadeesh 116699 N/A DependencyNeverSatisfied
2692331 vajagadeesh 116458 N/A DependencyNeverSatisfied
2694798 vajagadeesh 114790 N/A DependencyNeverSatisfied
2426714 aakarande 107227 N/A DependencyNeverSatisfied
2426715 aakarande 107225 N/A Dependency
2426647 aakarande 107225 N/A DependencyNeverSatisfied
2618870 oiguest 88897 gres/gpu:1 Dependency
2618869 oiguest 88897 gres/gpu:1 Dependency
2618868 oiguest 88897 gres/gpu:1 Dependency
2618867 oiguest 88897 gres/gpu:1 Dependency
2618866 oiguest 88897 gres/gpu:1 DependencyNeverSatisfied
2725681_[0-19] adfield 85196 gres/gpu:A100:1 DependencyNeverSatisfied
2725682 adfield 85196 N/A DependencyNeverSatisfied
2768830 mttimko 83662 N/A Dependency
2768827 mttimko 83662 N/A Dependency
2778061_[2-7,10,30-33] mttimko 73111 N/A Priority
2778062_[1-21%8] mttimko 72211 N/A Priority
2735815_5 egsmith 69118 gres/gpu:1 Dependency
2735815_4 egsmith 69118 gres/gpu:1 Dependency
2735815_3 egsmith 69118 gres/gpu:1 Dependency
2735815_2 egsmith 69118 gres/gpu:1 Dependency
2735815_1 egsmith 69118 gres/gpu:1 Dependency
2735815_0 egsmith 69118 gres/gpu:1 Dependency
2735814_[0-5%2] egsmith 69118 gres/gpu:1 Dependency
2735813_[0-5%6] egsmith 69118 gres/gpu:1 Dependency
2735812_[0-5%6] egsmith 69118 gres/gpu:1 Dependency
2777668 mataeikachooei 63672 gres/gpu:1 Priority
2777667 mataeikachooei 63672 gres/gpu:1 Priority
2777666 mataeikachooei 63672 gres/gpu:1 Priority
2777722 mataeikachooei 63672 gres/gpu:1 Priority
2777721 mataeikachooei 63672 gres/gpu:1 Priority
2777720 mataeikachooei 63672 gres/gpu:1 Priority
2777719 mataeikachooei 63672 gres/gpu:1 Priority
2777718 mataeikachooei 63672 gres/gpu:1 Priority
2777717 mataeikachooei 63672 gres/gpu:1 Priority
2777716 mataeikachooei 63672 gres/gpu:1 Priority
2777715 mataeikachooei 63672 gres/gpu:1 Priority
2777714 mataeikachooei 63672 gres/gpu:1 Priority
2777713 mataeikachooei 63672 gres/gpu:1 Priority
2777712 mataeikachooei 63672 gres/gpu:1 Priority
2777711 mataeikachooei 63672 gres/gpu:1 Priority
2777710 mataeikachooei 63672 gres/gpu:1 Priority
2777709 mataeikachooei 63672 gres/gpu:1 Priority
2777708 mataeikachooei 63672 gres/gpu:1 Priority
2777707 mataeikachooei 63672 gres/gpu:1 Priority
2777706 mataeikachooei 63672 gres/gpu:1 Priority
2777705 mataeikachooei 63672 gres/gpu:1 Priority
2777704 mataeikachooei 63672 gres/gpu:1 Priority
2777703 mataeikachooei 63672 gres/gpu:1 Priority
2777702 mataeikachooei 63672 gres/gpu:1 Priority
2777701 mataeikachooei 63672 gres/gpu:1 Priority
2777700 mataeikachooei 63672 gres/gpu:1 Priority
2777699 mataeikachooei 63672 gres/gpu:1 Priority
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2768836 mttimko 92658 N/A Dependency
2778124 mttimko 81900 N/A BeginTime
2755315 egsmith 71185 gres/gpu:V100:1 Nodes required for job are DOWN, DRAINED or reserved for jobs in higher priority partitions
2734654 qli7 36128 gres/gpu:H200:1 Priority
2774556 kle6 24600 gres/gpu:1 Dependency
2777019 dsingh1 16832 gres/gpu:1,gres/gpumem:44G Dependency
2776548 qli7 15676 gres/gpu:H200:1 Priority
2776547 qli7 15675 gres/gpu:H200:1 Priority
2776546 qli7 15674 gres/gpu:H200:1 Priority
2751495 dsingh1 12114 N/A Dependency
2751494_[10-11] dsingh1 3114 gres/gpu:1,gres/gpumem:24G QOSMaxGRESPerUser
2777864 dsingh1 1 gres/gpu:1,gres/gpumem:16G QOSMaxGRESPerUser
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
     19 N/A gpu-5-28
     17 N/A gpu-5-43
     15 N/A gpu-6-18
     15 N/A compute-4-08
     15 N/A compute-4-06
     14 N/A gpu-6-19
     12 N/A gpu-5-44
     11 N/A gpu-5-27
     10 N/A gpu-5-25
     10 N/A gpu-5-22
      9 N/A gpu-5-41
      8 N/A compute-3-04
      8 N/A compute-2-08
      8 N/A compute-2-07
      7 N/A gpu-5-42
      7 N/A compute-4-05
      7 N/A compute-2-05
      7 N/A compute-2-02
      7 N/A compute-2-01
      6 N/A compute-2-06
      6 N/A compute-2-04
      5 N/A compute-2-03
      4 gres/gpu:H200:1 gpu-5-31
      4 N/A compute-3-06
      3 gres/gpu:1 gpu-5-42
      3 gres/gpu:1 gpu-5-41
      3 gres/gpu:1 gpu-5-25
      3 gres/gpu:1 gpu-5-22
      3 gres/gpu:1 gpu-4-15
      3 gres/gpu:1 gpu-4-12
$ sinfo -p short -N -o %N %G %C %T --noheader
aswin-02 (null) 0/64/0/64 reserved
aswin-03 (null) 0/64/0/64 reserved
aswin-04 (null) 0/64/0/64 reserved
aswin-05 (null) 0/64/0/64 reserved
aswin-06 (null) 0/64/0/64 reserved
aswin-07 (null) 0/64/0/64 reserved
aswin-08 (null) 0/64/0/64 reserved
compute-2-01 (null) 64/0/0/64 allocated
compute-2-02 (null) 57/7/0/64 mixed
compute-2-03 (null) 56/8/0/64 mixed
compute-2-04 (null) 48/16/0/64 mixed
compute-2-05 (null) 56/8/0/64 mixed
compute-2-06 (null) 52/12/0/64 mixed
compute-2-07 (null) 56/8/0/64 mixed
compute-2-08 (null) 56/8/0/64 mixed
compute-3-01 (null) 177/15/0/192 mixed-
compute-3-02 (null) 176/16/0/192 mixed-
compute-3-03 (null) 184/8/0/192 mixed-
compute-3-04 (null) 192/0/0/192 allocated
compute-3-05 (null) 176/16/0/192 mixed-
compute-3-06 (null) 192/0/0/192 allocated
compute-3-07 (null) 176/16/0/192 mixed-
compute-3-08 (null) 178/14/0/192 mixed-
compute-4-01 (null) 128/0/0/128 allocated
compute-4-02 (null) 76/52/0/128 mixed
compute-4-03 (null) 128/0/0/128 allocated
compute-4-05 (null) 120/8/0/128 mixed
compute-4-06 (null) 119/9/0/128 mixed
compute-4-07 (null) 128/0/0/128 allocated
compute-4-08 (null) 110/18/0/128 mixed
gpu-3-01 gpu:V100:10(S:0-1),gpumem:no_consume:32G 0/0/80/80 drained
gpu-4-11 gpu:A100:4,gpumem:no_consume:80G 57/7/0/64 mixed-
gpu-4-12 gpu:A100:4,gpumem:no_consume:80G 56/8/0/64 mixed-
gpu-4-14 gpu:A100:4,gpumem:no_consume:80G 0/0/64/64 down*
gpu-4-15 gpu:A100:4,gpumem:no_consume:80G 56/8/0/64 mixed-
gpu-5-11 gpu:H100:4(S:0-1),gpumem:no_consume:80G 16/112/0/128 mixed
gpu-5-21 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 42/54/0/96 mixed
gpu-5-22 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 74/22/0/96 mixed
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 80/16/0/96 mixed
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 drained
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 76/20/0/96 mixed
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 90/6/0/96 mixed
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 92/4/0/96 mixed
gpu-5-28 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 94/2/0/96 mixed
gpu-5-31 gpu:H200:8(S:0-1),gpumem:no_consume:141G 36/92/0/128 mixed-
gpu-5-32 gpu:H200:8(S:0-1),gpumem:no_consume:141G 32/96/0/128 mixed-
gpu-5-41 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96/0/0/96 allocated
gpu-5-42 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 94/2/0/96 mixed
gpu-5-43 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 74/22/0/96 mixed
gpu-5-44 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 68/28/0/96 mixed
gpu-6-01 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-02 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-03 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed
gpu-6-04 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed
gpu-6-05 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-06 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 6/90/0/96 mixed
gpu-6-07 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 32/64/0/96 mixed
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 10/86/0/96 mixed
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 4/92/0/96 mixed
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 4/92/0/96 mixed
gpu-6-14 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed
gpu-6-15 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 drained
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 80/16/0/96 mixed
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 76/20/0/96 mixed
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 0/96/0/96 reserved
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 0/0/112/112 down*
```

## sacct 2778663

```
$ sacct -P -j 2778663 --format=JobID,JobName%30,Partition,State,ExitCode,Submit,Start,End,Elapsed,MaxRSS,ReqMem,AllocTRES%60,NodeList
JobID|JobName|Partition|State|ExitCode|Submit|Start|End|Elapsed|MaxRSS|ReqMem|AllocTRES|NodeList
2778663_0|q_inf2_runs|long|COMPLETED|0:0|2026-12-13T04:56:20|2026-12-13T04:56:39|2026-12-13T05:25:04|00:28:25||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-04
2778663_0.batch|batch||COMPLETED|0:0|2026-12-13T04:56:39|2026-12-13T04:56:39|2026-12-13T05:25:04|00:28:25|4660380K||cpu=16,mem=64G,node=1|compute-2-04
2778663_1|q_inf2_runs|long|RUNNING|0:0|2026-12-13T04:56:20|2026-12-13T04:56:39|Unknown|00:30:58||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-03
2778663_1.batch|batch||RUNNING|0:0|2026-12-13T04:56:39|2026-12-13T04:56:39|Unknown|00:30:58|||cpu=16,mem=64G,node=1|compute-2-03
2778663_2|q_inf2_runs|long|COMPLETED|0:0|2026-12-13T04:56:20|2026-12-13T04:56:39|2026-12-13T05:08:51|00:12:12||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-02
2778663_2.batch|batch||COMPLETED|0:0|2026-12-13T04:56:39|2026-12-13T04:56:39|2026-12-13T05:08:51|00:12:12|2818480K||cpu=16,mem=64G,node=1|compute-3-02
2778663_3|q_inf2_runs|long|COMPLETED|0:0|2026-12-13T04:56:20|2026-12-13T04:56:39|2026-12-13T05:07:21|00:10:42||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2778663_3.batch|batch||COMPLETED|0:0|2026-12-13T04:56:39|2026-12-13T04:56:39|2026-12-13T05:07:21|00:10:42|6643448K||cpu=16,mem=64G,node=1|compute-3-05
2778663_4|q_inf2_runs|long|COMPLETED|0:0|2026-12-13T04:56:20|2026-12-13T04:56:39|2026-12-13T05:09:34|00:12:55||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-02
2778663_4.batch|batch||COMPLETED|0:0|2026-12-13T04:56:39|2026-12-13T04:56:39|2026-12-13T05:09:34|00:12:55|2962232K||cpu=16,mem=64G,node=1|compute-4-02
2778663_5|q_inf2_runs|long|COMPLETED|0:0|2026-12-13T04:56:20|2026-12-13T04:56:39|2026-12-13T05:12:11|00:15:32||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-08
2778663_5.batch|batch||COMPLETED|0:0|2026-12-13T04:56:39|2026-12-13T04:56:39|2026-12-13T05:12:11|00:15:32|2831964K||cpu=16,mem=64G,node=1|compute-4-08
2778663_6|q_inf2_runs|long|COMPLETED|0:0|2026-12-13T04:56:20|2026-12-13T04:56:39|2026-12-13T05:05:31|00:08:52||64G|billing=16,cpu=16,mem=64G,node=1|gpu-5-25
2778663_6.batch|batch||COMPLETED|0:0|2026-12-13T04:56:39|2026-12-13T04:56:39|2026-12-13T05:05:31|00:08:52|2948008K||cpu=16,mem=64G,node=1|gpu-5-25
2778663_7|q_inf2_runs|long|COMPLETED|0:0|2026-12-13T04:56:20|2026-12-13T04:56:39|2026-12-13T05:15:43|00:19:04||64G|billing=16,cpu=16,mem=64G,node=1|gpu-5-26
2778663_7.batch|batch||COMPLETED|0:0|2026-12-13T04:56:39|2026-12-13T04:56:39|2026-12-13T05:15:43|00:19:04|3523064K||cpu=16,mem=64G,node=1|gpu-5-26
2778663_8|q_inf2_runs|long|COMPLETED|0:0|2026-12-13T04:56:20|2026-12-13T04:56:39|2026-12-13T05:06:38|00:09:59||64G|billing=16,cpu=16,mem=64G,node=1|gpu-5-22
2778663_8.batch|batch||COMPLETED|0:0|2026-12-13T04:56:39|2026-12-13T04:56:39|2026-12-13T05:06:38|00:09:59|2865068K||cpu=16,mem=64G,node=1|gpu-5-22
2778663_9|q_inf2_runs|long|COMPLETED|0:0|2026-12-13T04:56:20|2026-12-13T04:56:39|2026-12-13T05:07:24|00:10:45||64G|billing=16,cpu=16,mem=64G,node=1|gpu-5-21
2778663_9.batch|batch||COMPLETED|0:0|2026-12-13T04:56:39|2026-12-13T04:56:39|2026-12-13T05:07:24|00:10:45|2727184K||cpu=16,mem=64G,node=1|gpu-5-21
2778663_10|q_inf2_runs|long|COMPLETED|0:0|2026-12-13T04:56:20|2026-12-13T04:56:39|2026-12-13T05:10:06|00:13:27||64G|billing=16,cpu=16,mem=64G,node=1|gpu-5-21
2778663_10.batch|batch||COMPLETED|0:0|2026-12-13T04:56:39|2026-12-13T04:56:39|2026-12-13T05:10:06|00:13:27|2918216K||cpu=16,mem=64G,node=1|gpu-5-21
2778663_11|q_inf2_runs|long|COMPLETED|0:0|2026-12-13T04:56:20|2026-12-13T04:56:39|2026-12-13T05:07:40|00:11:01||64G|billing=16,cpu=16,mem=64G,node=1|gpu-5-21
2778663_11.batch|batch||COMPLETED|0:0|2026-12-13T04:56:39|2026-12-13T04:56:39|2026-12-13T05:07:40|00:11:01|2585044K||cpu=16,mem=64G,node=1|gpu-5-21
2778663_12|q_inf2_runs|long|COMPLETED|0:0|2026-12-13T04:56:20|2026-12-13T05:05:44|2026-12-13T05:14:08|00:08:24||64G|billing=16,cpu=16,mem=64G,node=1|gpu-5-25
2778663_12.batch|batch||COMPLETED|0:0|2026-12-13T05:05:44|2026-12-13T05:05:44|2026-12-13T05:14:08|00:08:24|2526380K||cpu=16,mem=64G,node=1|gpu-5-25
2778663_13|q_inf2_runs|long|COMPLETED|0:0|2026-12-13T04:56:20|2026-12-13T05:06:45|2026-12-13T05:16:24|00:09:39||64G|billing=16,cpu=16,mem=64G,node=1|gpu-5-22
2778663_13.batch|batch||COMPLETED|0:0|2026-12-13T05:06:45|2026-12-13T05:06:45|2026-12-13T05:16:24|00:09:39|2537488K||cpu=16,mem=64G,node=1|gpu-5-22
2778663_14|q_inf2_runs|long|COMPLETED|0:0|2026-12-13T04:56:20|2026-12-13T05:07:45|2026-12-13T05:15:42|00:07:57||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2778663_14.batch|batch||COMPLETED|0:0|2026-12-13T05:07:45|2026-12-13T05:07:45|2026-12-13T05:15:42|00:07:57|2468996K||cpu=16,mem=64G,node=1|compute-3-05
2778663_15|q_inf2_runs|long|COMPLETED|0:0|2026-12-13T04:56:20|2026-12-13T05:07:45|2026-12-13T05:17:20|00:09:35||64G|billing=16,cpu=16,mem=64G,node=1|gpu-5-21
2778663_15.batch|batch||COMPLETED|0:0|2026-12-13T05:07:45|2026-12-13T05:07:45|2026-12-13T05:17:20|00:09:35|2520648K||cpu=16,mem=64G,node=1|gpu-5-21
2778663_16|q_inf2_runs|long|COMPLETED|0:0|2026-12-13T04:56:20|2026-12-13T05:07:45|2026-12-13T05:17:03|00:09:18||64G|billing=16,cpu=16,mem=64G,node=1|gpu-5-21
2778663_16.batch|batch||COMPLETED|0:0|2026-12-13T05:07:45|2026-12-13T05:07:45|2026-12-13T05:17:03|00:09:18|2522988K||cpu=16,mem=64G,node=1|gpu-5-21
2778663_17|q_inf2_runs|long|COMPLETED|0:0|2026-12-13T04:56:20|2026-12-13T05:09:16|2026-12-13T05:19:55|00:10:39||64G|billing=16,cpu=16,mem=64G,node=1|gpu-6-20
2778663_17.batch|batch||COMPLETED|0:0|2026-12-13T05:09:16|2026-12-13T05:09:16|2026-12-13T05:19:55|00:10:39|2942408K||cpu=16,mem=64G,node=1|gpu-6-20
2778663_18|q_inf2_runs|long|COMPLETED|0:0|2026-12-13T04:56:20|2026-12-13T05:09:47|2026-12-13T05:22:25|00:12:38||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-02
2778663_18.batch|batch||COMPLETED|0:0|2026-12-13T05:09:47|2026-12-13T05:09:47|2026-12-13T05:22:25|00:12:38|2543392K||cpu=16,mem=64G,node=1|compute-4-02
2778663_19|q_inf2_runs|long|COMPLETED|0:0|2026-12-13T04:56:20|2026-12-13T05:10:17|2026-12-13T05:20:55|00:10:38||64G|billing=16,cpu=16,mem=64G,node=1|gpu-5-21
2778663_19.batch|batch||COMPLETED|0:0|2026-12-13T05:10:17|2026-12-13T05:10:17|2026-12-13T05:20:55|00:10:38|2486592K||cpu=16,mem=64G,node=1|gpu-5-21
2778663_20|q_inf2_runs|long|COMPLETED|0:0|2026-12-13T04:56:20|2026-12-13T05:12:18|2026-12-13T05:26:55|00:14:37||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-08
2778663_20.batch|batch||COMPLETED|0:0|2026-12-13T05:12:18|2026-12-13T05:12:18|2026-12-13T05:26:55|00:14:37|2495492K||cpu=16,mem=64G,node=1|compute-4-08
2778663_21|q_inf2_runs|long|COMPLETED|0:0|2026-12-13T04:56:20|2026-12-13T05:14:19|2026-12-13T05:25:49|00:11:30||64G|billing=16,cpu=16,mem=64G,node=1|gpu-5-25
2778663_21.batch|batch||COMPLETED|0:0|2026-12-13T05:14:19|2026-12-13T05:14:19|2026-12-13T05:25:49|00:11:30|3096780K||cpu=16,mem=64G,node=1|gpu-5-25
2778663_22|q_inf2_runs|long|COMPLETED|0:0|2026-12-13T04:56:20|2026-12-13T05:15:50|2026-12-13T05:26:54|00:11:04||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2778663_22.batch|batch||COMPLETED|0:0|2026-12-13T05:15:50|2026-12-13T05:15:50|2026-12-13T05:26:54|00:11:04|2512316K||cpu=16,mem=64G,node=1|compute-3-05
2778663_23|q_inf2_runs|long|RUNNING|0:0|2026-12-13T04:56:20|2026-12-13T05:15:50|Unknown|00:11:47||64G|billing=16,cpu=16,mem=64G,node=1|gpu-5-26
2778663_23.batch|batch||RUNNING|0:0|2026-12-13T05:15:50|2026-12-13T05:15:50|Unknown|00:11:47|||cpu=16,mem=64G,node=1|gpu-5-26
2778663_24|q_inf2_runs|long|COMPLETED|0:0|2026-12-13T04:56:20|2026-12-13T05:16:51|2026-12-13T05:27:01|00:10:10||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-02
2778663_24.batch|batch||COMPLETED|0:0|2026-12-13T05:16:51|2026-12-13T05:16:51|2026-12-13T05:27:01|00:10:10|2488208K||cpu=16,mem=64G,node=1|compute-3-02
```

## tail $LF_WORK/inflow_v2/inf1_sep2023_leominster_20m_inflow/w9_stdout.txt

```
missing (or name refused): inflow_v2/inf1_sep2023_leominster_20m_inflow/w9_stdout.txt
```

## tail $LF_WORK/inflow_v2/inf1_aug2021_worcester_20m_inflow/w9_stdout.txt

```
$ tail -n 60 /home/mgeldokla/scratch/lisflood/inflow_v2/inf1_aug2021_worcester_20m_inflow/w9_stdout.txt
04:57:31 w9 LISFLOOD-FP benchmark: aug2021_proto_inf1_aug2021_worcester_20m_inflow box (168000.0, 875000.0, 188000.0, 895000.0) res 20.0 m, 18 h from 2021-08-19T09:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
04:57:31 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
04:58:40 probe: {'quadrants': {'NW': 0.05369, 'NE': 0.00894, 'SW': 0.00894, 'SE': 0.00031}, 'flip_y': False, 'flip_x': False, 'scale': 1.0, 'probe_B_ratio': 1.0, 'convention': 'forward'}
04:58:41 elevation: 4 tiles of 10 m
04:58:41 edges (raw DEM at RES): N: nan 0, z 93.3..321.6, median 176.3, >1 m below inner 131 | S: nan 0, z 86.9..241.9, median 169.3, >1 m below inner 170 | W: nan 0, z 145.2..331.1, median 245.7, >1 m below inner 206 | E: nan 0, z 75.8..189.5, median 113.2, >1 m below inner 103
04:58:41 row 0 (north edge) every 20th cell: 321.6 309.9 252.9 226.0 240.5 266.5 293.5 267.7 262.3 240.3 241.2 252.6 248.7 222.0 176.8 171.2 175.4 164.4 170.9 179.1 215.4 209.1 212.5 178.4 152.1 133.8 122.0 116.0 112.1 160.4 178.5 148.9 134.8 138.3 167.4 192.0 213.1 195.2 182.6 172.8 143.6 121.4 129.9 105.5 109.5 99.3 95.8 100.8 94.1 105.7
04:58:41 row 1 every 20th cell: 321.0 309.8 255.5 225.3 238.5 265.1 291.7 266.9 262.3 240.2 240.1 251.5 247.4 221.9 176.3 170.0 174.8 163.8 171.0 180.4 216.0 209.4 212.6 178.1 154.3 136.3 121.3 116.4 113.0 161.0 178.1 147.2 134.9 137.4 165.8 193.0 211.0 193.6 181.6 172.4 141.8 121.2 131.2 106.4 109.6 99.3 95.0 100.8 94.3 103.7
04:58:41 grid 1000 x 1000 = 1.00 M cells at 20 m; sea 0.0%
04:58:41 NLCD impervious: 4/4 tiles, mean 21.4% paved
04:58:42 channels: 59,305 cells burnt, mean 0.12 m (volume-equivalent)
04:58:42 crossings: 1347 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 416 notches joined to their outlet (813 cells)
04:58:44 LF_CHAN_ENFORCE=1: 12,295 of 63,952 channel cells lowered (mean 0.67 m, max 9.92 m, cap 10.0 m), 30 corner steps closed
04:58:46 depressions (4-connected): 22,814 cells carved (mean 0.34 m, max 3.92 m), 67 basins deeper than the cap kept, 2s
04:58:46 LF_LOSS=cn: AMC II, mean CN 64.2 (HSG A-D + NLCD impervious)
05:00:11 LF_PHASE: 0.0% of the precipitation frozen (max 0.0 mm water as snow), min 2 m temperature 20.1 C; 0 of 13 wet hours without a temperature (kept as rain)
05:00:11 rain: max 121 mm, mean 68 mm over 18 h; missing []
05:00:11 effective rain (CN) mean 17 mm of 68 mm (25%)
05:00:11 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
05:00:11 edges (model DEM): N: nan 0, z 93.3..321.6, median 176.3, >1 m below inner 131 | S: nan 0, z 86.9..241.9, median 169.3, >1 m below inner 167 | W: nan 0, z 145.1..331.1, median 245.7, >1 m below inner 206 | E: nan 0, z 75.8..189.5, median 113.2, >1 m below inner 99
05:00:11 model row 0 every 20th cell: 321.6 309.9 252.9 226.0 240.5 266.5 293.5 267.7 262.3 240.3 241.2 252.6 248.7 222.0 176.8 171.2 175.4 164.4 170.9 179.1 215.4 209.1 212.5 178.4 152.1 133.8 122.0 116.0 112.1 160.4 178.5 148.9 134.8 138.3 167.4 192.0 213.1 195.2 182.6 172.8 143.6 121.4 129.9 105.5 109.5 99.3 95.8 100.4 94.1 105.7
05:00:11 edge flags: sea N/S/W/E 0/0/0/0, chan 39/52/54/55, water 42/71/27/75, rain total row 0 mean 8 mm vs box 17 mm
05:00:11 Manning n: channel/water 0.035, land mean 0.086
05:00:12 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 17.06 -> 13.32 mm (78% kept); solver infiltration off
05:00:12 inflow (prep): IN00 W edge 62.3 km2, donor 01125000 x 0.28, peak 5.88 m3/s
05:00:12 inflow (prep): IN01 W edge 13.76 km2, donor 01111212 x 0.022, peak 0.85 m3/s
05:00:12 inflow (prep): IN02 N edge 13.73 km2, donor 01111212 x 0.022, peak 0.85 m3/s
05:00:12 inflow (prep): IN03 N edge 11.91 km2, donor 01111212 x 0.019, peak 0.74 m3/s
05:00:12 LF_INFLOW=usgs: 4 inflow point sources
05:00:12 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | bdyfile run.bdy | qoutput | hazard
```
