# Turing diagnostics: diag_xings_head

2026-12-04T05:31:09Z on compute-2-01.int.turing.wpi.edu, job 2651691, repo 8b21b04b1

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
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn100_i20_c
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn100_i20_n
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn100_i38_c
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn100_i38_n
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn80_i13_c
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_rc_sep2023_x2_cn80_i13_n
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
29G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_a_m1100z
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_18z_nb10p90
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_18z_nb20p75
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_18z_raw
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_sep2023_18z
34G	/home/mgeldokla/scratch/lisflood/amcnwm_v1
41G	/home/mgeldokla/scratch/lisflood/inlets_v1
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_any
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_t2
$ du -sh /home/mgeldokla/scratch/lisflood
6.3T	/home/mgeldokla/scratch/lisflood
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
short* up 1-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
short* up 1-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
short* up 1-00:00:00 30 (null) 64+ 512000+
short* up 1-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
short* up 1-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
short* up 1-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
long up 7-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
long up 7-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
long up 7-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
long up 7-00:00:00 30 (null) 64+ 512000+
long up 7-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
long up 7-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
long up 7-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
quick up 12:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
quick up 12:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
quick up 12:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
quick up 12:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
quick up 12:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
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
scavenger up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
scavenger up infinite 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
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
2600464 q_dm_sep2022_vp_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2651690 flood_queue short PENDING 0:00 20:00 (BeginTime) N/A
2647359_7 q_fcd3_forecast_d3_2026120400_post short RUNNING 2:13:48 8:00:00 compute-2-03 N/A
2651691 q_diag_xings_head short RUNNING 0:13 30:00 compute-2-01 N/A
array tasks expanded: 4, job records: 4
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2600464 short     mgeldokl     118216          0      50906      66305          6       1000
        2651690 short     mgeldokl      67310          0          0      66305          5       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G mixed
      4 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G mixed-
      7 aswin-02 EPYC-7543 (null) reserved
      1 compute-2-02 EPYC-7543,AMD (null) allocated
      7 compute-2-01 EPYC-7543,AMD (null) mixed
      1 compute-3-04 EPYC-9654,AMD (null) allocated
      1 compute-3-03 EPYC-9654,AMD (null) idle
      6 compute-3-01 EPYC-9654,AMD (null) mixed
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G mixed-
      2 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G mixed-
      2 compute-4-01 Intel,6767P (null) idle
      5 compute-4-03 Intel,6767P (null) mixed
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G reserved
      1 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed
     11 gpu-5-22 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed-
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
2589697 zhuang5 126919 N/A Dependency
2600464 mgeldokla 118216 N/A DependencyNeverSatisfied
2426714 aakarande 107239 N/A DependencyNeverSatisfied
2426715 aakarande 107237 N/A Dependency
2426647 aakarande 107237 N/A DependencyNeverSatisfied
2639607 vajagadeesh 77366 N/A DependencyNeverSatisfied
2639732 vajagadeesh 77332 N/A DependencyNeverSatisfied
2639864 vajagadeesh 77272 N/A DependencyNeverSatisfied
2641633 vajagadeesh 76702 N/A DependencyNeverSatisfied
2644072 vajagadeesh 75848 N/A DependencyNeverSatisfied
2618167_[0-2,4-7] rvwani 75487 gres/gpu:4 Priority
2596010_11 rvwani 73942 gres/gpu:4 Priority
2650729 ffteixeira 73812 N/A Dependency
2650728 ffteixeira 73812 N/A Dependency
2650727 ffteixeira 73812 N/A Dependency
2650726 ffteixeira 73812 N/A Dependency
2650725 ffteixeira 73812 N/A Dependency
2650724 ffteixeira 73812 N/A Dependency
2631484 wzhao8 73777 gres/gpu:1,gres/gpumem:44G Priority
2651618 vajagadeesh 73732 N/A Dependency
2651617 vajagadeesh 73732 N/A Dependency
2651600 vajagadeesh 73732 N/A Dependency
2651598 vajagadeesh 73732 N/A Dependency
2651588 vajagadeesh 73732 N/A Dependency
2651587 vajagadeesh 73732 N/A Dependency
2632058 wzhao8 73607 gres/gpu:1,gres/gpumem:44G Priority
2596010_13 rvwani 72714 gres/gpu:4 Priority
2651690 mgeldokla 67310 N/A BeginTime
2626647_[4-11] rvwani 66430 gres/gpu:1 Priority
2651481 wzhao8 65532 N/A Dependency
2651476 wzhao8 65532 N/A Dependency
2645004 mataeikachooei 62279 gres/gpu:4 Priority
2645003 mataeikachooei 62279 gres/gpu:4 Priority
2645002 mataeikachooei 62279 gres/gpu:4 Priority
2645001 mataeikachooei 62279 gres/gpu:4 Priority
2623115 egsmith 59573 gres/gpu:1 Dependency
2651692 lxu7 58627 gres/gpu:1,gres/gpumem:80G Priority
2651507_[21-100%20] rxu3 49463 N/A JobArrayTaskLimit
2644985 rsaadatifard 45842 gres/gpu:4 Priority
2615758 xzeng4 40089 N/A Dependency
2618870 oiguest 24621 gres/gpu:1 Dependency
2618869 oiguest 24621 gres/gpu:1 Dependency
2618868 oiguest 24621 gres/gpu:1 Dependency
2618867 oiguest 24621 gres/gpu:1 Dependency
2618866 oiguest 24621 gres/gpu:1 DependencyNeverSatisfied
2644589 ajamali 23534 gres/gpu:H200:1 Priority
2645993 ajamali 22974 gres/gpu:H200:1 Priority
2646083 ajamali 22912 gres/gpu:H200:1 Priority
2647938 ajamali 22439 gres/gpu:H200:1 Priority
2633945_[1-4] tdappenzeller 20509 gres/gpu:1,gres/gpumem:140G Priority
2634542_[7-8] tdappenzeller 19928 gres/gpu:2,gres/gpumem:140G Priority
2634541_[5-6] tdappenzeller 19928 gres/gpu:1,gres/gpumem:140G Priority
2642141_[2-31%4] xzeng4 18915 gres/gpu:A100:1 Priority
2642143 xzeng4 18915 N/A Dependency
2642145 xzeng4 18913 N/A Dependency
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2647050 ynooran 79136 N/A Dependency
2645904 wzhao8 75907 gres/gpu:1,gres/gpumem:43G QOSMaxGRESPerUser
2645989 wzhao8 75892 gres/gpu:1,gres/gpumem:33G QOSMaxGRESPerUser
2646002 wzhao8 75891 gres/gpu:1,gres/gpumem:44G QOSMaxGRESPerUser
2646129 wzhao8 75813 gres/gpu:1,gres/gpumem:44G QOSMaxGRESPerUser
2646247 wzhao8 75797 gres/gpu:1,gres/gpumem:44G QOSMaxGRESPerUser
2651458 wzhao8 74537 gres/gpu:1 Nodes required for job are DOWN, DRAINED or reserved for jobs in higher priority partitions
2651480 wzhao8 74532 gres/gpu:L40S:1 Dependency
2629907 tvnguyen 63255 gres/gpu:H200:1 Dependency
2628224 pbaskar 23548 gres/gpu:L40S:1 Dependency
2628222 pbaskar 23548 gres/gpu:L40S:1 Dependency
2647916 cgaddipati 6116 gres/gpu:rtx_pro_6000_b:1 Dependency
2647915 cgaddipati 6116 gres/gpu:rtx_pro_6000_b:1 Dependency
2647914 cgaddipati 6116 gres/gpu:rtx_pro_6000_b:1 Dependency
2647913 cgaddipati 6116 gres/gpu:rtx_pro_6000_b:1 Dependency
2647912 cgaddipati 6116 gres/gpu:rtx_pro_6000_b:1 Dependency
2647911 cgaddipati 6116 gres/gpu:rtx_pro_6000_b:1 Dependency
2647910 cgaddipati 6116 gres/gpu:rtx_pro_6000_b:1 Dependency
2647909 cgaddipati 6116 gres/gpu:rtx_pro_6000_b:1 Dependency
2647908 cgaddipati 6116 gres/gpu:rtx_pro_6000_b:1 Dependency
2647907 cgaddipati 6116 gres/gpu:rtx_pro_6000_b:1 Dependency
2647906 cgaddipati 6116 gres/gpu:rtx_pro_6000_b:1 Dependency
2647905 cgaddipati 6116 gres/gpu:rtx_pro_6000_b:1 Dependency
2647904 cgaddipati 6116 gres/gpu:rtx_pro_6000_b:1 Dependency
2647903 cgaddipati 6116 gres/gpu:rtx_pro_6000_b:1 Dependency
2647901 cgaddipati 6116 gres/gpu:rtx_pro_6000_b:1 Dependency
2647900 cgaddipati 6116 gres/gpu:rtx_pro_6000_b:1 Dependency
2647899 cgaddipati 6116 gres/gpu:rtx_pro_6000_b:1 Dependency
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
     18 N/A compute-2-01
     11 N/A compute-2-02
      9 N/A compute-2-04
      6 N/A compute-2-08
      4 N/A compute-3-04
      3 gres/gpu:H200:1 gpu-5-32
      3 gres/gpu:H200:1 gpu-5-31
      3 gres/gpu:1 gpu-5-44
      3 gres/gpu:1 gpu-5-42
      3 gres/gpu:1 gpu-4-12
      3 N/A compute-4-07
      3 N/A compute-3-02
      3 N/A compute-2-03
      2 gres/gpu:A100:1 gpu-4-14
      2 gres/gpu:1,gres/gpumem:48G gpu-5-27
      2 gres/gpu:1,gres/gpumem:46G gpu-5-41
      2 gres/gpu:1,gres/gpumem:46G gpu-5-21
      2 gres/gpu:1,gres/gpumem:45G gpu-5-26
      2 gres/gpu:1,gres/gpumem:45G gpu-5-22
      2 gres/gpu:1 gpu-6-19
      2 gres/gpu:1 gpu-6-16
      2 gres/gpu:1 gpu-6-15
      2 gres/gpu:1 gpu-6-09
      2 gres/gpu:1 gpu-6-05
      2 gres/gpu:1 gpu-6-02
      2 gres/gpu:1 gpu-5-43
      2 gres/gpu:1 gpu-5-41
      2 gres/gpu:1 gpu-5-25
      2 gres/gpu:1 gpu-5-24
      2 gres/gpu:1 gpu-5-23
$ sinfo -p short -N -o %N %G %C %T --noheader
aswin-02 (null) 0/64/0/64 reserved
aswin-03 (null) 0/64/0/64 reserved
aswin-04 (null) 0/64/0/64 reserved
aswin-05 (null) 0/64/0/64 reserved
aswin-06 (null) 0/64/0/64 reserved
aswin-07 (null) 0/64/0/64 reserved
aswin-08 (null) 0/64/0/64 reserved
compute-2-01 (null) 60/4/0/64 mixed
compute-2-02 (null) 64/0/0/64 allocated
compute-2-03 (null) 62/2/0/64 mixed
compute-2-04 (null) 59/5/0/64 mixed
compute-2-05 (null) 63/1/0/64 mixed
compute-2-06 (null) 32/32/0/64 mixed
compute-2-07 (null) 38/26/0/64 mixed
compute-2-08 (null) 43/21/0/64 mixed
compute-3-01 (null) 148/44/0/192 mixed
compute-3-02 (null) 176/16/0/192 mixed
compute-3-03 (null) 0/192/0/192 idle
compute-3-04 (null) 192/0/0/192 allocated
compute-3-05 (null) 96/96/0/192 mixed
compute-3-06 (null) 88/104/0/192 mixed
compute-3-07 (null) 24/168/0/192 mixed
compute-3-08 (null) 128/64/0/192 mixed
compute-4-01 (null) 0/128/0/128 idle
compute-4-02 (null) 0/128/0/128 idle
compute-4-03 (null) 64/64/0/128 mixed
compute-4-05 (null) 41/87/0/128 mixed
compute-4-06 (null) 9/119/0/128 mixed
compute-4-07 (null) 50/78/0/128 mixed
compute-4-08 (null) 116/12/0/128 mixed
gpu-3-01 gpu:V100:10(S:0-1),gpumem:no_consume:32G 0/0/80/80 drained
gpu-4-11 gpu:A100:4,gpumem:no_consume:80G 14/50/0/64 mixed-
gpu-4-12 gpu:A100:4,gpumem:no_consume:80G 24/40/0/64 mixed-
gpu-4-14 gpu:A100:4,gpumem:no_consume:80G 24/40/0/64 mixed-
gpu-4-15 gpu:A100:4,gpumem:no_consume:80G 20/44/0/64 mixed-
gpu-5-11 gpu:H100:4(S:0-1),gpumem:no_consume:80G 16/112/0/128 mixed-
gpu-5-21 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 24/72/0/96 mixed
gpu-5-22 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 30/66/0/96 mixed-
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 20/76/0/96 mixed-
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 22/74/0/96 mixed-
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 60/36/0/96 mixed-
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 26/70/0/96 mixed-
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 14/82/0/96 mixed-
gpu-5-28 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 40/56/0/96 mixed-
gpu-5-31 gpu:H200:8(S:0-1),gpumem:no_consume:141G 44/84/0/128 mixed-
gpu-5-32 gpu:H200:8(S:0-1),gpumem:no_consume:141G 72/56/0/128 mixed-
gpu-5-41 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 32/64/0/96 mixed-
gpu-5-42 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 14/82/0/96 mixed-
gpu-5-43 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 84/12/0/96 mixed-
gpu-5-44 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 30/66/0/96 mixed-
gpu-6-01 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed
gpu-6-02 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-03 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 36/60/0/96 mixed-
gpu-6-04 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed-
gpu-6-05 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-06 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 4/92/0/96 mixed
gpu-6-07 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 36/60/0/96 mixed-
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 6/90/0/96 mixed-
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 36/60/0/96 mixed-
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed-
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-14 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 6/90/0/96 mixed-
gpu-6-15 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 4/0/92/96 draining
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed-
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 48/48/0/96 mixed-
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 0/96/0/96 reserved
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 10/102/0/112 mixed
```

## tail $LF_WORK/run_sep2021_proto_dm_sep2021_ref/out/xings.json

```
$ tail -n 400 /home/mgeldokla/scratch/lisflood/run_sep2021_proto_dm_sep2021_ref/out/xings.json
{"note": "crossing notches: block rows r0..r1-1, cols c0..c1-1; zmin lowest ground within LF_BREACH_M, zcrest highest DEM cell of the block before the cut, zcut notch level, n_eq Manning n of a sized notch (LF_BREACH_SIZED), q_peak_m3s peak flow through the block (LF_QOUT, 30-min snapshots)", "sized": false, "qout": true, "crossings": [{"id": "u50780", "r": 856, "c": 3764, "r0": 855, "r1": 858, "c
```

## tail $LF_WORK/run_sep2021_proto_dm_sep2021_ref/out/w9_log.txt

```
$ tail -n 400 /home/mgeldokla/scratch/lisflood/run_sep2021_proto_dm_sep2021_ref/out/w9_log.txt
17:16:00 edges (raw DEM at RES): N: nan 0, z 28.3..553.8, median 286.5, >1 m below inner 786 | S: nan 0, z 26.4..342.4, median 161.1, >1 m below inner 620 | W: nan 0, z 83.5..357.3, median 214.7, >1 m below inner 1149 | E: nan 0, z 27.8..133.5, median 59.9, >1 m below inner 677
17:16:00 row 0 (north edge) every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 177.2 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.9 357.4 330.1 310.6 317.1 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.9 330.2 334.8 335.8 342.9 358.7 3
17:16:00 row 1 every 20th cell: 134.5 133.0 134.4 144.3 140.4 161.1 216.2 223.8 177.6 178.8 179.5 202.3 251.3 268.0 306.9 292.7 261.7 259.5 271.6 283.5 326.2 336.0 342.6 305.7 316.5 313.3 289.9 292.4 348.4 385.3 405.7 339.1 342.4 361.3 362.1 390.1 383.1 367.7 352.9 357.5 327.9 309.8 315.1 340.0 319.7 312.8 332.6 336.3 324.8 353.6 318.8 314.9 333.0 323.2 331.1 335.0 336.4 342.5 356.6 320.0 308.7 31
17:16:00 grid 4500 x 3900 = 17.55 M cells at 20 m; sea 0.0%
17:16:03 NLCD impervious: 30/30 tiles, mean 8.1% paved
17:16:04 channels: 921,400 cells burnt, mean 0.15 m (volume-equivalent)
17:16:05 crossings: 10736 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 3467 notches joined to their outlet (6854 cells)
17:16:05 NLCD impervious: 30/30 tiles, mean 8.1% paved
17:16:06 channels: 921,400 cells burnt, mean 0.15 m (volume-equivalent)
17:16:06 crossings: 10736 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 3467 notches joined to their outlet (6854 cells)
17:16:31 LF_CHAN_ENFORCE=1: 186,378 of 959,683 channel cells lowered (mean 0.63 m, max 9.97 m, cap 10.0 m), 450 corner steps closed
17:16:33 LF_CHAN_ENFORCE=1: 186,378 of 959,683 channel cells lowered (mean 0.63 m, max 9.97 m, cap 10.0 m), 450 corner steps closed
17:16:34 LF_CHAN_ENFORCE=1: 186,378 of 959,683 channel cells lowered (mean 0.63 m, max 9.97 m, cap 10.0 m), 450 corner steps closed
17:16:36 LF_CHAN_ENFORCE=1: 186,378 of 959,683 channel cells lowered (mean 0.63 m, max 9.97 m, cap 10.0 m), 450 corner steps closed
17:16:37 LF_CHAN_ENFORCE=1: 186,378 of 959,683 channel cells lowered (mean 0.63 m, max 9.97 m, cap 10.0 m), 450 corner steps closed
17:16:37 LF_CHAN_ENFORCE=1: 186,378 of 959,683 channel cells lowered (mean 0.63 m, max 9.97 m, cap 10.0 m), 450 corner steps closed
17:16:40 LF_CHAN_ENFORCE=1: 186,378 of 959,683 channel cells lowered (mean 0.63 m, max 9.97 m, cap 10.0 m), 450 corner steps closed
17:16:50 LF_CHAN_ENFORCE=1: 186,378 of 959,683 channel cells lowered (mean 0.63 m, max 9.97 m, cap 10.0 m), 450 corner steps closed
17:17:05 depressions (4-connected): 380,212 cells carved (mean 0.29 m, max 4.0 m), 1298 basins deeper than the cap kept, 34s
17:17:06 LF_LOSS=cn: AMC II, mean CN 59.4 (HSG A-D + NLCD impervious)
17:17:06 depressions (4-connected): 380,212 cells carved (mean 0.29 m, max 4.0 m), 1298 basins deeper than the cap kept, 33s
17:17:07 LF_LOSS=cn: AMC II, mean CN 59.4 (HSG A-D + NLCD impervious)
17:17:07 depressions (4-connected): 380,212 cells carved (mean 0.29 m, max 4.0 m), 1298 basins deeper than the cap kept, 34s
17:17:08 LF_LOSS=cn: AMC II, mean CN 59.4 (HSG A-D + NLCD impervious)
17:17:10 depressions (4-connected): 380,212 cells carved (mean 0.29 m, max 4.0 m), 1298 basins deeper than the cap kept, 33s
17:17:10 LF_LOSS=cn: AMC II, mean CN 59.4 (HSG A-D + NLCD impervious)
17:17:10 depressions (4-connected): 380,212 cells carved (mean 0.29 m, max 4.0 m), 1298 basins deeper than the cap kept, 34s
17:17:11 depressions (4-connected): 380,212 cells carved (mean 0.29 m, max 4.0 m), 1298 basins deeper than the cap kept, 34s
17:17:11 LF_LOSS=cn: AMC II, mean CN 59.4 (HSG A-D + NLCD impervious)
17:17:11 LF_LOSS=cn: AMC II, mean CN 59.4 (HSG A-D + NLCD impervious)
17:17:14 depressions (4-connected): 380,212 cells carved (mean 0.29 m, max 4.0 m), 1298 basins deeper than the cap kept, 33s
17:17:15 LF_LOSS=cn: AMC II, mean CN 59.4 (HSG A-D + NLCD impervious)
17:17:17 HRRR 2026-11-28 11z: forecast hours 1-18 (cycle horizon 18 h), 30 dry drain-down hours; window {'rows': [751, 789], 'cols': [1576, 1611], 'shape': (38, 35), 'neighbourhood': '20,90', 'volume_preserving': False}
17:17:18 rain: max 1 mm, mean 0 mm over 48 h; missing []
17:17:21 HRRR 2026-11-28 08z: forecast hours 1-18 (cycle horizon 18 h), 30 dry drain-down hours; window {'rows': [751, 789], 'cols': [1576, 1611], 'shape': (38, 35), 'neighbourhood': '20,90', 'volume_preserving': False}
17:17:21 rain: max 0 mm, mean 0 mm over 48 h; missing []
17:17:25 HRRR 2026-11-28 00z: forecast hours 1-48 (cycle horizon 48 h), 0 dry drain-down hours; window {'rows': [751, 789], 'cols': [1576, 1611], 'shape': (38, 35), 'neighbourhood': '20,90', 'volume_preserving': False}
17:17:25 rain: max 2 mm, mean 1 mm over 48 h; missing []
17:17:27 HRRR 2026-11-28 09z: forecast hours 1-18 (cycle horizon 18 h), 30 dry drain-down hours; window {'rows': [751, 789], 'cols': [1576, 1611], 'shape': (38, 35), 'neighbourhood': '20,90', 'volume_preserving': False}
17:17:28 rain: max 0 mm, mean 0 mm over 48 h; missing []
17:17:28 HRRR 2026-11-28 06z: forecast hours 1-48 (cycle horizon 48 h), 0 dry drain-down hours; window {'rows': [751, 789], 'cols': [1576, 1611], 'shape': (38, 35), 'neighbourhood': '20,90', 'volume_preserving': False}
17:17:28 HRRR 2026-11-28 12z: forecast hours 1-48 (cycle horizon 48 h), 0 dry drain-down hours; window {'rows': [751, 789], 'cols': [1576, 1611], 'shape': (38, 35), 'neighbourhood': '20,90', 'volume_preserving': False}
17:17:28 HRRR 2026-11-27 18z: forecast hours 1-48 (cycle horizon 48 h), 0 dry drain-down hours; window {'rows': [751, 789], 'cols': [1576, 1611], 'shape': (38, 35), 'neighbourhood': '20,90', 'volume_preserving': False}
17:17:29 rain: max 1 mm, mean 0 mm over 48 h; missing []
17:17:29 rain: max 13 mm, mean 8 mm over 48 h; missing []
17:17:29 rain: max 12 mm, mean 7 mm over 48 h; missing []
17:17:30 effective rain (CN) mean 0 mm of 0 mm (7%)
17:17:30 edges (model DEM): N: nan 0, z 26.1..553.8, median 286.4, >1 m below inner 778 | S: nan 0, z 25.1..342.4, median 161.1, >1 m below inner 617 | W: nan 0, z 82.0..357.3, median 214.7, >1 m below inner 1145 | E: nan 0, z 25.6..133.5, median 59.9, >1 m below inner 681
17:17:30 model row 0 every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 176.9 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.1 357.4 330.1 310.6 317.0 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.6 330.2 334.8 335.8 342.9 358.7 320.7 30
17:17:30 edge flags: sea N/S/W/E 0/0/0/0, chan 192/212/217/367, water 192/424/202/470, rain total row 0 mean 0 mm vs box 0 mm
17:17:33 Manning n: channel/water 0.035, land mean 0.082
17:17:33 effective rain (CN) mean 0 mm of 0 mm (5%)
17:17:33 edges (model DEM): N: nan 0, z 26.1..553.8, median 286.4, >1 m below inner 778 | S: nan 0, z 25.1..342.4, median 161.1, >1 m below inner 617 | W: nan 0, z 82.0..357.3, median 214.7, >1 m below inner 1145 | E: nan 0, z 25.6..133.5, median 59.9, >1 m below inner 681
17:17:33 model row 0 every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 176.9 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.1 357.4 330.1 310.6 317.0 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.6 330.2 334.8 335.8 342.9 358.7 320.7 30
17:17:34 edge flags: sea N/S/W/E 0/0/0/0, chan 192/212/217/367, water 192/424/202/470, rain total row 0 mean 0 mm vs box 0 mm
17:17:35 effective rain (CN) mean 0 mm of 1 mm (7%)
17:17:36 edges (model DEM): N: nan 0, z 26.1..553.8, median 286.4, >1 m below inner 778 | S: nan 0, z 25.1..342.4, median 161.1, >1 m below inner 617 | W: nan 0, z 82.0..357.3, median 214.7, >1 m below inner 1145 | E: nan 0, z 25.6..133.5, median 59.9, >1 m below inner 681
17:17:36 model row 0 every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 176.9 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.1 357.4 330.1 310.6 317.0 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.6 330.2 334.8 335.8 342.9 358.7 320.7 30
17:17:36 edge flags: sea N/S/W/E 0/0/0/0, chan 192/212/217/367, water 192/424/202/470, rain total row 0 mean 0 mm vs box 0 mm
17:17:36 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 0.0 -> 0.0 mm (0% kept); solver infiltration off
17:17:36 Manning n: channel/water 0.035, land mean 0.082
17:17:38 effective rain (CN) mean 0 mm of 0 mm (6%)
17:17:39 edges (model DEM): N: nan 0, z 26.1..553.8, median 286.4, >1 m below inner 778 | S: nan 0, z 25.1..342.4, median 161.1, >1 m below inner 617 | W: nan 0, z 82.0..357.3, median 214.7, >1 m below inner 1145 | E: nan 0, z 25.6..133.5, median 59.9, >1 m below inner 681
17:17:39 model row 0 every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 176.9 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.1 357.4 330.1 310.6 317.0 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.6 330.2 334.8 335.8 342.9 358.7 320.7 30
17:17:39 Manning n: channel/water 0.035, land mean 0.082
17:17:39 edge flags: sea N/S/W/E 0/0/0/0, chan 192/212/217/367, water 192/424/202/470, rain total row 0 mean 0 mm vs box 0 mm
17:17:39 effective rain (CN) mean 1 mm of 7 mm (7%)
17:17:39 edges (model DEM): N: nan 0, z 26.1..553.8, median 286.4, >1 m below inner 778 | S: nan 0, z 25.1..342.4, median 161.1, >1 m below inner 617 | W: nan 0, z 82.0..357.3, median 214.7, >1 m below inner 1145 | E: nan 0, z 25.6..133.5, median 59.9, >1 m below inner 681
17:17:39 model row 0 every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 176.9 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.1 357.4 330.1 310.6 317.0 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.6 330.2 334.8 335.8 342.9 358.7 320.7 30
17:17:39 effective rain (CN) mean 1 mm of 8 mm (7%)
17:17:39 depressions (4-connected): 380,212 cells carved (mean 0.29 m, max 4.0 m), 1298 basins deeper than the cap kept, 49s
17:17:39 edges (model DEM): N: nan 0, z 26.1..553.8, median 286.4, >1 m below inner 778 | S: nan 0, z 25.1..342.4, median 161.1, >1 m below inner 617 | W: nan 0, z 82.0..357.3, median 214.7, >1 m below inner 1145 | E: nan 0, z 25.6..133.5, median 59.9, >1 m below inner 681
17:17:39 model row 0 every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 176.9 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.1 357.4 330.1 310.6 317.0 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.6 330.2 334.8 335.8 342.9 358.7 320.7 30
17:17:39 edge flags: sea N/S/W/E 0/0/0/0, chan 192/212/217/367, water 192/424/202/470, rain total row 0 mean 0 mm vs box 1 mm
17:17:39 edge flags: sea N/S/W/E 0/0/0/0, chan 192/212/217/367, water 192/424/202/470, rain total row 0 mean 0 mm vs box 1 mm
17:17:40 LF_LOSS=cn: AMC II, mean CN 59.4 (HSG A-D + NLCD impervious)
17:17:41 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 0.01 -> 0.0 mm (0% kept); solver infiltration off
17:17:42 Manning n: channel/water 0.035, land mean 0.082
17:17:42 Manning n: channel/water 0.035, land mean 0.082
17:17:42 Manning n: channel/water 0.035, land mean 0.082
17:17:43 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 0.09 -> 0.0 mm (0% kept); solver infiltration off
17:17:43 effective rain (CN) mean 0 mm of 0 mm (7%)
17:17:43 edges (model DEM): N: nan 0, z 26.1..553.8, median 286.4, >1 m below inner 778 | S: nan 0, z 25.1..342.4, median 161.1, >1 m below inner 617 | W: nan 0, z 82.0..357.3, median 214.7, >1 m below inner 1145 | E: nan 0, z 25.6..133.5, median 59.9, >1 m below inner 681
17:17:43 model row 0 every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 176.9 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.1 357.4 330.1 310.6 317.0 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.6 330.2 334.8 335.8 342.9 358.7 320.7 30
17:17:43 edge flags: sea N/S/W/E 0/0/0/0, chan 192/212/217/367, water 192/424/202/470, rain total row 0 mean 0 mm vs box 0 mm
17:17:46 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 0.01 -> 0.0 mm (0% kept); solver infiltration off
17:17:46 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 0.5 -> 0.01 mm (2% kept); solver infiltration off
17:17:46 Manning n: channel/water 0.035, land mean 0.082
17:17:46 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 0.59 -> 0.23 mm (39% kept); solver infiltration off
17:17:51 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 0.0 -> 0.0 mm (0% kept); solver infiltration off
17:17:52 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 172800 | initial_tstep 1 | massint 300 | saveint 300 | fpfric 0.08 | acceleration | cuda | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput
17:17:52 LF_STAGE=post: solver results of the solve stage (2071s)
17:17:52 CUDA: t = 0 snapshot replaced by the start file (the initial state), as the CPU build writes it
17:17:52 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 172800 | initial_tstep 1 | massint 300 | saveint 300 | fpfric 0.08 | acceleration | cuda | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput
17:17:52 HRRR 2026-11-28 10z: forecast hours 1-18 (cycle horizon 18 h), 30 dry drain-down hours; window {'rows': [751, 789], 'cols': [1576, 1611], 'shape': (38, 35), 'neighbourhood': '20,90', 'volume_preserving': False}
17:17:52 LF_STAGE=post: solver results of the solve stage (2041s)
17:17:52 CUDA: t = 0 snapshot replaced by the start file (the initial state), as the CPU build writes it
17:17:53 rain: max 0 mm, mean 0 mm over 48 h; missing []
17:18:00 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 172800 | initial_tstep 1 | massint 300 | saveint 300 | fpfric 0.08 | acceleration | cuda | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput
17:18:00 LF_STAGE=post: solver results of the solve stage (2099s)
17:18:00 CUDA: t = 0 snapshot replaced by the start file (the initial state), as the CPU build writes it
17:18:02 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 172800 | initial_tstep 1 | massint 300 | saveint 300 | fpfric 0.08 | acceleration | cuda | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput
17:18:02 LF_STAGE=post: solver results of the solve stage (2156s)
17:18:02 CUDA: t = 0 snapshot replaced by the start file (the initial state), as the CPU build writes it
17:18:04 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 172800 | initial_tstep 1 | massint 300 | saveint 300 | fpfric 0.08 | acceleration | cuda | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput
17:18:04 LF_STAGE=post: solver results of the solve stage (2295s)
17:18:04 CUDA: t = 0 snapshot replaced by the start file (the initial state), as the CPU build writes it
17:18:05 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 172800 | initial_tstep 1 | massint 300 | saveint 300 | fpfric 0.08 | acceleration | cuda | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput
17:18:05 LF_STAGE=post: solver results of the solve stage (2121s)
17:18:05 CUDA: t = 0 snapshot replaced by the start file (the initial state), as the CPU build writes it
17:18:06 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 172800 | initial_tstep 1 | massint 300 | saveint 300 | fpfric 0.08 | acceleration | cuda | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput
17:18:06 LF_STAGE=post: solver results of the solve stage (2128s)
17:18:06 CUDA: t = 0 snapshot replaced by the start file (the initial state), as the CPU build writes it
17:18:10 effective rain (CN) mean 0 mm of 0 mm (7%)
17:18:10 edges (model DEM): N: nan 0, z 26.1..553.8, median 286.4, >1 m below inner 778 | S: nan 0, z 25.1..342.4, median 161.1, >1 m below inner 617 | W: nan 0, z 82.0..357.3, median 214.7, >1 m below inner 1145 | E: nan 0, z 25.6..133.5, median 59.9, >1 m below inner 681
17:18:10 model row 0 every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 176.9 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.1 357.4 330.1 310.6 317.0 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.6 330.2 334.8 335.8 342.9 358.7 320.7 30
17:18:10 edge flags: sea N/S/W/E 0/0/0/0, chan 192/212/217/367, water 192/424/202/470, rain total row 0 mean 0 mm vs box 0 mm
17:18:13 Manning n: channel/water 0.035, land mean 0.082
17:18:19 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 0.01 -> 0.0 mm (0% kept); solver infiltration off
17:18:30 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 172800 | initial_tstep 1 | massint 300 | saveint 300 | fpfric 0.08 | acceleration | cuda | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput
17:18:30 LF_STAGE=post: solver results of the solve stage (2094s)
17:18:30 CUDA: t = 0 snapshot replaced by the start file (the initial state), as the CPU build writes it
17:43:34 peak wet (hmax >= 10 cm, land) 4.7 km2; largest snapshot wet area 1.9 km2; 577 snapshots
17:43:34 flux files scaled by 20 (unit-width q from the CUDA solver -> m3/s)
17:43:55 peak wet (hmax >= 10 cm, land) 4.7 km2; largest snapshot wet area 1.9 km2; 577 snapshots
17:43:55 flux files scaled by 20 (unit-width q from the CUDA solver -> m3/s)
17:44:22 peak wet (hmax >= 10 cm, land) 4.7 km2; largest snapshot wet area 1.9 km2; 577 snapshots
17:44:22 flux files scaled by 20 (unit-width q from the CUDA solver -> m3/s)
17:45:57 peak wet (hmax >= 10 cm, land) 4.7 km2; largest snapshot wet area 1.9 km2; 577 snapshots
17:45:57 flux files scaled by 20 (unit-width q from the CUDA solver -> m3/s)
17:47:45 peak wet (hmax >= 10 cm, land) 4.7 km2; largest snapshot wet area 1.9 km2; 577 snapshots
17:47:45 flux files scaled by 20 (unit-width q from the CUDA solver -> m3/s)
17:47:51 peak wet (hmax >= 10 cm, land) 4.7 km2; largest snapshot wet area 1.9 km2; 577 snapshots
17:47:51 flux files scaled by 20 (unit-width q from the CUDA solver -> m3/s)
17:48:32 peak wet (hmax >= 10 cm, land) 4.7 km2; largest snapshot wet area 1.9 km2; 577 snapshots
17:48:32 flux files scaled by 20 (unit-width q from the CUDA solver -> m3/s)
17:49:07 peak wet (hmax >= 10 cm, land) 4.7 km2; largest snapshot wet area 1.9 km2; 577 snapshots
17:49:07 flux files scaled by 20 (unit-width q from the CUDA solver -> m3/s)
18:26:11 fluxes: 577 snapshots read in 2556s; gauge peak flow 
18:27:56 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026112812_m4/out
18:28:01 fluxes: 577 snapshots read in 2619s; gauge peak flow 
18:28:47 fluxes: 577 snapshots read in 2691s; gauge peak flow 
18:29:49 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026112812_m6/out
18:30:28 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026112812_m7/out
18:30:58 fluxes: 577 snapshots read in 2701s; gauge peak flow 
18:32:49 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026112812_m5/out
18:38:56 fluxes: 577 snapshots read in 3065s; gauge peak flow 
18:39:06 fluxes: 577 snapshots read in 3080s; gauge peak flow 
18:41:00 fluxes: 577 snapshots read in 3148s; gauge peak flow 
18:41:10 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026112812_m0/out
18:41:18 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026112812_m1/out
18:42:47 fluxes: 577 snapshots read in 3220s; gauge peak flow 
18:43:23 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026112812_m3/out
18:45:10 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026112812_m2/out
19:01:38 w9 LISFLOOD-FP benchmark: aug2023_proto_dm_aug2023_ref box (128000.0, 856000.0, 206000.0, 946000.0) res 20.0 m, 18 h from 2023-08-08T07:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
19:01:38 w9 LISFLOOD-FP benchmark: aug2026_proto_dm_aug2026_ref box (128000.0, 856000.0, 206000.0, 946000.0) res 20.0 m, 18 h from 2026-08-03T04:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
19:01:38 w9 LISFLOOD-FP benchmark: aug2023b_proto_dm_aug2023b_ref box (128000.0, 856000.0, 206000.0, 946000.0) res 20.0 m, 18 h from 2023-08-18T05:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
19:01:38 built /home/mgeldokla/scratch/lisflood/build_cuda/lisflood (CUDA True) in 0s
19:01:38 built /home/mgeldokla/scratch/lisflood/build_cuda/lisflood (CUDA True) in 0s
19:01:38 LF_STAGE=post: probe result from the solve stage, solver not run
19:01:38 LF_STAGE=post: probe result from the solve stage, solver not run
19:01:38 LF_STAGE=post: probe result from the solve stage, solver not run
19:01:42 elevation: 30 tiles of 10 m
19:01:42 elevation: 30 tiles of 10 m
19:01:47 edges (raw DEM at RES): N: nan 0, z 28.3..553.8, median 286.5, >1 m below inner 786 | S: nan 0, z 26.4..342.4, median 161.1, >1 m below inner 620 | W: nan 0, z 83.5..357.3, median 214.7, >1 m below inner 1149 | E: nan 0, z 27.8..133.5, median 59.9, >1 m below inner 677
19:01:47 row 0 (north edge) every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 177.2 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.9 357.4 330.1 310.6 317.1 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.9 330.2 334.8 335.8 342.9 358.7 3
19:01:47 edges (raw DEM at RES): N: nan 0, z 28.3..553.8, median 286.5, >1 m below inner 786 | S: nan 0, z 26.4..342.4, median 161.1, >1 m below inner 620 | W: nan 0, z 83.5..357.3, median 214.7, >1 m below inner 1149 | E: nan 0, z 27.8..133.5, median 59.9, >1 m below inner 677
19:01:47 row 1 every 20th cell: 134.5 133.0 134.4 144.3 140.4 161.1 216.2 223.8 177.6 178.8 179.5 202.3 251.3 268.0 306.9 292.7 261.7 259.5 271.6 283.5 326.2 336.0 342.6 305.7 316.5 313.3 289.9 292.4 348.4 385.3 405.7 339.1 342.4 361.3 362.1 390.1 383.1 367.7 352.9 357.5 327.9 309.8 315.1 340.0 319.7 312.8 332.6 336.3 324.8 353.6 318.8 314.9 333.0 323.2 331.1 335.0 336.4 342.5 356.6 320.0 308.7 31
19:01:47 row 0 (north edge) every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 177.2 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.9 357.4 330.1 310.6 317.1 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.9 330.2 334.8 335.8 342.9 358.7 3
19:01:47 row 1 every 20th cell: 134.5 133.0 134.4 144.3 140.4 161.1 216.2 223.8 177.6 178.8 179.5 202.3 251.3 268.0 306.9 292.7 261.7 259.5 271.6 283.5 326.2 336.0 342.6 305.7 316.5 313.3 289.9 292.4 348.4 385.3 405.7 339.1 342.4 361.3 362.1 390.1 383.1 367.7 352.9 357.5 327.9 309.8 315.1 340.0 319.7 312.8 332.6 336.3 324.8 353.6 318.8 314.9 333.0 323.2 331.1 335.0 336.4 342.5 356.6 320.0 308.7 31
19:01:47 grid 4500 x 3900 = 17.55 M cells at 20 m; sea 0.0%
19:01:47 grid 4500 x 3900 = 17.55 M cells at 20 m; sea 0.0%
19:01:47 edges (raw DEM at RES): N: nan 0, z 28.3..553.8, median 286.5, >1 m below inner 786 | S: nan 0, z 26.4..342.4, median 161.1, >1 m below inner 620 | W: nan 0, z 83.5..357.3, median 214.7, >1 m below inner 1149 | E: nan 0, z 27.8..133.5, median 59.9, >1 m below inner 677
19:01:48 row 0 (north edge) every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 177.2 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.9 357.4 330.1 310.6 317.1 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.9 330.2 334.8 335.8 342.9 358.7 3
19:01:48 row 1 every 20th cell: 134.5 133.0 134.4 144.3 140.4 161.1 216.2 223.8 177.6 178.8 179.5 202.3 251.3 268.0 306.9 292.7 261.7 259.5 271.6 283.5 326.2 336.0 342.6 305.7 316.5 313.3 289.9 292.4 348.4 385.3 405.7 339.1 342.4 361.3 362.1 390.1 383.1 367.7 352.9 357.5 327.9 309.8 315.1 340.0 319.7 312.8 332.6 336.3 324.8 353.6 318.8 314.9 333.0 323.2 331.1 335.0 336.4 342.5 356.6 320.0 308.7 31
19:01:48 grid 4500 x 3900 = 17.55 M cells at 20 m; sea 0.0%
19:01:52 NLCD impervious: 30/30 tiles, mean 8.1% paved
19:01:52 NLCD impervious: 30/30 tiles, mean 8.1% paved
19:01:53 NLCD impervious: 30/30 tiles, mean 8.1% paved
19:01:53 channels: 921,400 cells burnt, mean 0.15 m (volume-equivalent)
19:01:53 channels: 921,400 cells burnt, mean 0.15 m (volume-equivalent)
19:01:54 crossings: 10736 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 3467 notches joined to their outlet (6854 cells)
19:01:54 crossings: 10736 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 3467 notches joined to their outlet (6854 cells)
19:01:54 channels: 921,400 cells burnt, mean 0.15 m (volume-equivalent)
19:01:55 crossings: 10736 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 3467 notches joined to their outlet (6854 cells)
19:02:25 LF_CHAN_ENFORCE=1: 186,378 of 959,683 channel cells lowered (mean 0.63 m, max 9.97 m, cap 10.0 m), 450 corner steps closed
19:02:28 LF_CHAN_ENFORCE=1: 186,378 of 959,683 channel cells lowered (mean 0.63 m, max 9.97 m, cap 10.0 m), 450 corner steps closed
19:02:29 LF_CHAN_ENFORCE=1: 186,378 of 959,683 channel cells lowered (mean 0.63 m, max 9.97 m, cap 10.0 m), 450 corner steps closed
19:02:55 depressions (4-connected): 380,212 cells carved (mean 0.29 m, max 4.0 m), 1298 basins deeper than the cap kept, 29s
19:02:56 LF_LOSS=cn: AMC II, mean CN 59.4 (HSG A-D + NLCD impervious)
19:03:04 depressions (4-connected): 380,212 cells carved (mean 0.29 m, max 4.0 m), 1298 basins deeper than the cap kept, 35s
19:03:05 LF_LOSS=cn: AMC II, mean CN 59.4 (HSG A-D + NLCD impervious)
19:03:05 w9 LISFLOOD-FP benchmark: sep2022_proto_dm_sep2022_ref box (128000.0, 856000.0, 206000.0, 946000.0) res 20.0 m, 18 h from 2022-09-05T06:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
19:03:05 built /home/mgeldokla/scratch/lisflood/build_cuda/lisflood (CUDA True) in 0s
19:03:06 LF_STAGE=post: probe result from the solve stage, solver not run
19:03:06 depressions (4-connected): 380,212 cells carved (mean 0.29 m, max 4.0 m), 1298 basins deeper than the cap kept, 37s
19:03:07 LF_LOSS=cn: AMC II, mean CN 59.4 (HSG A-D + NLCD impervious)
19:03:08 elevation: 30 tiles of 10 m
19:03:14 edges (raw DEM at RES): N: nan 0, z 28.3..553.8, median 286.5, >1 m below inner 786 | S: nan 0, z 26.4..342.4, median 161.1, >1 m below inner 620 | W: nan 0, z 83.5..357.3, median 214.7, >1 m below inner 1149 | E: nan 0, z 27.8..133.5, median 59.9, >1 m below inner 677
19:03:14 row 0 (north edge) every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 177.2 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.9 357.4 330.1 310.6 317.1 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.9 330.2 334.8 335.8 342.9 358.7 3
19:03:14 row 1 every 20th cell: 134.5 133.0 134.4 144.3 140.4 161.1 216.2 223.8 177.6 178.8 179.5 202.3 251.3 268.0 306.9 292.7 261.7 259.5 271.6 283.5 326.2 336.0 342.6 305.7 316.5 313.3 289.9 292.4 348.4 385.3 405.7 339.1 342.4 361.3 362.1 390.1 383.1 367.7 352.9 357.5 327.9 309.8 315.1 340.0 319.7 312.8 332.6 336.3 324.8 353.6 318.8 314.9 333.0 323.2 331.1 335.0 336.4 342.5 356.6 320.0 308.7 31
19:03:14 grid 4500 x 3900 = 17.55 M cells at 20 m; sea 0.0%
19:03:18 NLCD impervious: 30/30 tiles, mean 8.1% paved
19:03:20 channels: 921,400 cells burnt, mean 0.15 m (volume-equivalent)
19:03:20 crossings: 10736 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 3467 notches joined to their outlet (6854 cells)
19:03:57 LF_CHAN_ENFORCE=1: 186,378 of 959,683 channel cells lowered (mean 0.63 m, max 9.97 m, cap 10.0 m), 450 corner steps closed
19:04:28 depressions (4-connected): 380,212 cells carved (mean 0.29 m, max 4.0 m), 1298 basins deeper than the cap kept, 31s
19:04:29 LF_LOSS=cn: AMC II, mean CN 59.4 (HSG A-D + NLCD impervious)
19:04:31 w9 LISFLOOD-FP benchmark: sep2023_proto_dm_sep2023_ref box (128000.0, 856000.0, 206000.0, 946000.0) res 20.0 m, 36 h from 2023-09-11T16:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
19:04:31 built /home/mgeldokla/scratch/lisflood/build_cuda/lisflood (CUDA True) in 0s
19:04:31 LF_STAGE=post: probe result from the solve stage, solver not run
19:04:31 elevation: 30 tiles of 10 m
19:04:35 edges (raw DEM at RES): N: nan 0, z 28.3..553.8, median 286.5, >1 m below inner 786 | S: nan 0, z 26.4..342.4, median 161.1, >1 m below inner 620 | W: nan 0, z 83.5..357.3, median 214.7, >1 m below inner 1149 | E: nan 0, z 27.8..133.5, median 59.9, >1 m below inner 677
19:04:35 row 0 (north edge) every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 177.2 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.9 357.4 330.1 310.6 317.1 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.9 330.2 334.8 335.8 342.9 358.7 3
19:04:35 row 1 every 20th cell: 134.5 133.0 134.4 144.3 140.4 161.1 216.2 223.8 177.6 178.8 179.5 202.3 251.3 268.0 306.9 292.7 261.7 259.5 271.6 283.5 326.2 336.0 342.6 305.7 316.5 313.3 289.9 292.4 348.4 385.3 405.7 339.1 342.4 361.3 362.1 390.1 383.1 367.7 352.9 357.5 327.9 309.8 315.1 340.0 319.7 312.8 332.6 336.3 324.8 353.6 318.8 314.9 333.0 323.2 331.1 335.0 336.4 342.5 356.6 320.0 308.7 31
19:04:35 grid 4500 x 3900 = 17.55 M cells at 20 m; sea 0.0%
19:04:38 NLCD impervious: 30/30 tiles, mean 8.1% paved
19:04:39 channels: 921,400 cells burnt, mean 0.15 m (volume-equivalent)
19:04:40 crossings: 10736 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 3467 notches joined to their outlet (6854 cells)
19:04:47 rain: max 88 mm, mean 17 mm over 18 h; missing []
19:04:52 effective rain (CN) mean 2 mm of 17 mm (12%)
19:04:52 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
19:04:52 edges (model DEM): N: nan 0, z 26.1..553.8, median 286.4, >1 m below inner 778 | S: nan 0, z 25.1..342.4, median 161.1, >1 m below inner 617 | W: nan 0, z 82.0..357.3, median 214.7, >1 m below inner 1145 | E: nan 0, z 25.6..133.5, median 59.9, >1 m below inner 681
19:04:52 model row 0 every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 176.9 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.1 357.4 330.1 310.6 317.0 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.6 330.2 334.8 335.8 342.9 358.7 320.7 30
19:04:52 edge flags: sea N/S/W/E 0/0/0/0, chan 192/212/217/367, water 192/424/202/470, rain total row 0 mean 1 mm vs box 2 mm
19:04:54 Manning n: channel/water 0.035, land mean 0.082
19:04:57 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 2.03 -> 1.23 mm (61% kept); solver infiltration off
19:05:02 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | cuda | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput | hazard
19:05:02 LF_STAGE=post: solver results of the solve stage (225s)
19:05:02 CUDA: t = 0 snapshot replaced by the start file (the initial state), as the CPU build writes it
19:05:23 rain: max 125 mm, mean 52 mm over 18 h; missing []
19:05:24 rain: max 67 mm, mean 23 mm over 18 h; missing []
19:05:24 LF_CHAN_ENFORCE=1: 186,378 of 959,683 channel cells lowered (mean 0.63 m, max 9.97 m, cap 10.0 m), 450 corner steps closed
19:05:29 effective rain (CN) mean 8 mm of 52 mm (16%)
19:05:29 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
19:05:29 edges (model DEM): N: nan 0, z 26.1..553.8, median 286.4, >1 m below inner 778 | S: nan 0, z 25.1..342.4, median 161.1, >1 m below inner 617 | W: nan 0, z 82.0..357.3, median 214.7, >1 m below inner 1145 | E: nan 0, z 25.6..133.5, median 59.9, >1 m below inner 681
19:05:29 model row 0 every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 176.9 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.1 357.4 330.1 310.6 317.0 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.6 330.2 334.8 335.8 342.9 358.7 320.7 30
19:05:29 edge flags: sea N/S/W/E 0/0/0/0, chan 192/212/217/367, water 192/424/202/470, rain total row 0 mean 9 mm vs box 8 mm
19:05:30 effective rain (CN) mean 2 mm of 23 mm (10%)
19:05:30 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
19:05:30 edges (model DEM): N: nan 0, z 26.1..553.8, median 286.4, >1 m below inner 778 | S: nan 0, z 25.1..342.4, median 161.1, >1 m below inner 617 | W: nan 0, z 82.0..357.3, median 214.7, >1 m below inner 1145 | E: nan 0, z 25.6..133.5, median 59.9, >1 m below inner 681
19:05:30 model row 0 every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 176.9 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.1 357.4 330.1 310.6 317.0 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.6 330.2 334.8 335.8 342.9 358.7 320.7 30
19:05:30 edge flags: sea N/S/W/E 0/0/0/0, chan 192/212/217/367, water 192/424/202/470, rain total row 0 mean 1 mm vs box 2 mm
19:05:32 Manning n: channel/water 0.035, land mean 0.082
19:05:33 Manning n: channel/water 0.035, land mean 0.082
19:05:36 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 8.3 -> 4.03 mm (49% kept); solver infiltration off
19:05:36 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 2.3 -> 1.46 mm (63% kept); solver infiltration off
19:05:42 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | cuda | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput | hazard
19:05:42 LF_STAGE=post: solver results of the solve stage (250s)
19:05:42 CUDA: t = 0 snapshot replaced by the start file (the initial state), as the CPU build writes it
19:05:42 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | cuda | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput | hazard
19:05:42 LF_STAGE=post: solver results of the solve stage (218s)
19:05:43 CUDA: t = 0 snapshot replaced by the start file (the initial state), as the CPU build writes it
19:06:06 depressions (4-connected): 380,212 cells carved (mean 0.29 m, max 4.0 m), 1298 basins deeper than the cap kept, 41s
19:06:06 LF_LOSS=cn: AMC II, mean CN 59.4 (HSG A-D + NLCD impervious)
19:06:28 rain: max 110 mm, mean 25 mm over 18 h; missing []
19:06:34 effective rain (CN) mean 2 mm of 25 mm (10%)
19:06:34 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
19:06:34 edges (model DEM): N: nan 0, z 26.1..553.8, median 286.4, >1 m below inner 778 | S: nan 0, z 25.1..342.4, median 161.1, >1 m below inner 617 | W: nan 0, z 82.0..357.3, median 214.7, >1 m below inner 1145 | E: nan 0, z 25.6..133.5, median 59.9, >1 m below inner 681
19:06:34 model row 0 every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 176.9 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.1 357.4 330.1 310.6 317.0 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.6 330.2 334.8 335.8 342.9 358.7 320.7 30
19:06:34 edge flags: sea N/S/W/E 0/0/0/0, chan 192/212/217/367, water 192/424/202/470, rain total row 0 mean 2 mm vs box 2 mm
19:06:37 Manning n: channel/water 0.035, land mean 0.082
19:06:41 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 2.46 -> 1.24 mm (50% kept); solver infiltration off
19:06:49 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | cuda | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput | hazard
19:06:49 LF_STAGE=post: solver results of the solve stage (214s)
19:06:50 CUDA: t = 0 snapshot replaced by the start file (the initial state), as the CPU build writes it
19:07:35 peak wet (hmax >= 10 cm, land) 9.3 km2; largest snapshot wet area 3.8 km2; 37 snapshots
19:07:35 velocity ({'snapshots': 0, 'vmax_source': 'max of snapshots', 'dv_source': 'snapshot h x speed'}): peak speed on wet land p50/p95/max 0.00/0.00/0.00 m/s, peak dv max 0.00 m2/s, 0s
19:07:55 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_aug2023_proto_dm_aug2023_ref/out
19:08:55 peak wet (hmax >= 10 cm, land) 9.1 km2; largest snapshot wet area 3.4 km2; 37 snapshots
19:08:55 velocity ({'snapshots': 0, 'vmax_source': 'max of snapshots', 'dv_source': 'snapshot h x speed'}): peak speed on wet land p50/p95/max 0.00/0.00/0.00 m/s, peak dv max 0.00 m2/s, 0s
19:08:55 peak wet (hmax >= 10 cm, land) 40.2 km2; largest snapshot wet area 19.8 km2; 37 snapshots
19:08:55 velocity ({'snapshots': 0, 'vmax_source': 'max of snapshots', 'dv_source': 'snapshot h x speed'}): peak speed on wet land p50/p95/max 0.00/0.00/0.00 m/s, peak dv max 0.00 m2/s, 0s
19:09:21 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_aug2023b_proto_dm_aug2023b_ref/out
19:09:23 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_aug2026_proto_dm_aug2026_ref/out
19:09:39 peak wet (hmax >= 10 cm, land) 11.7 km2; largest snapshot wet area 5.1 km2; 37 snapshots
19:09:40 velocity ({'snapshots': 0, 'vmax_source': 'max of snapshots', 'dv_source': 'snapshot h x speed'}): peak speed on wet land p50/p95/max 0.00/0.00/0.00 m/s, peak dv max 0.00 m2/s, 0s
19:09:42 rain: max 198 mm, mean 38 mm over 36 h; missing []
19:09:51 effective rain (CN) mean 7 mm of 38 mm (18%)
19:09:51 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 36}
19:09:51 edges (model DEM): N: nan 0, z 26.1..553.8, median 286.4, >1 m below inner 778 | S: nan 0, z 25.1..342.4, median 161.1, >1 m below inner 617 | W: nan 0, z 82.0..357.3, median 214.7, >1 m below inner 1145 | E: nan 0, z 25.6..133.5, median 59.9, >1 m below inner 681
19:09:51 model row 0 every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 176.9 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.1 357.4 330.1 310.6 317.0 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.6 330.2 334.8 335.8 342.9 358.7 320.7 30
19:09:51 edge flags: sea N/S/W/E 0/0/0/0, chan 192/212/217/367, water 192/424/202/470, rain total row 0 mean 6 mm vs box 7 mm
19:09:54 Manning n: channel/water 0.035, land mean 0.082
19:09:58 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 6.97 -> 4.4 mm (63% kept); solver infiltration off
19:10:02 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_sep2022_proto_dm_sep2022_ref/out
19:10:11 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 129600 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | cuda | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput | hazard
19:10:11 LF_STAGE=post: solver results of the solve stage (435s)
19:10:11 CUDA: t = 0 snapshot replaced by the start file (the initial state), as the CPU build writes it
19:11:37 w9 LISFLOOD-FP benchmark: aug2021_proto_dm_aug2021_ref box (128000.0, 856000.0, 206000.0, 946000.0) res 20.0 m, 18 h from 2021-08-19T09:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
19:11:37 built /home/mgeldokla/scratch/lisflood/build_cuda/lisflood (CUDA True) in 0s
19:11:37 LF_STAGE=post: probe result from the solve stage, solver not run
19:11:37 elevation: 30 tiles of 10 m
19:11:41 edges (raw DEM at RES): N: nan 0, z 28.3..553.8, median 286.5, >1 m below inner 786 | S: nan 0, z 26.4..342.4, median 161.1, >1 m below inner 620 | W: nan 0, z 83.5..357.3, median 214.7, >1 m below inner 1149 | E: nan 0, z 27.8..133.5, median 59.9, >1 m below inner 677
19:11:41 row 0 (north edge) every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 177.2 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.9 357.4 330.1 310.6 317.1 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.9 330.2 334.8 335.8 342.9 358.7 3
19:11:41 row 1 every 20th cell: 134.5 133.0 134.4 144.3 140.4 161.1 216.2 223.8 177.6 178.8 179.5 202.3 251.3 268.0 306.9 292.7 261.7 259.5 271.6 283.5 326.2 336.0 342.6 305.7 316.5 313.3 289.9 292.4 348.4 385.3 405.7 339.1 342.4 361.3 362.1 390.1 383.1 367.7 352.9 357.5 327.9 309.8 315.1 340.0 319.7 312.8 332.6 336.3 324.8 353.6 318.8 314.9 333.0 323.2 331.1 335.0 336.4 342.5 356.6 320.0 308.7 31
19:11:42 grid 4500 x 3900 = 17.55 M cells at 20 m; sea 0.0%
19:11:44 NLCD impervious: 30/30 tiles, mean 8.1% paved
19:11:46 channels: 921,400 cells burnt, mean 0.15 m (volume-equivalent)
19:11:46 crossings: 10736 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 3467 notches joined to their outlet (6854 cells)
19:12:28 LF_CHAN_ENFORCE=1: 186,378 of 959,683 channel cells lowered (mean 0.63 m, max 9.97 m, cap 10.0 m), 450 corner steps closed
19:13:05 depressions (4-connected): 380,212 cells carved (mean 0.29 m, max 4.0 m), 1298 basins deeper than the cap kept, 37s
19:13:06 LF_LOSS=cn: AMC II, mean CN 59.4 (HSG A-D + NLCD impervious)
19:14:57 rain: max 127 mm, mean 44 mm over 18 h; missing []
19:15:01 effective rain (CN) mean 7 mm of 44 mm (16%)
19:15:01 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
19:15:01 edges (model DEM): N: nan 0, z 26.1..553.8, median 286.4, >1 m below inner 778 | S: nan 0, z 25.1..342.4, median 161.1, >1 m below inner 617 | W: nan 0, z 82.0..357.3, median 214.7, >1 m below inner 1145 | E: nan 0, z 25.6..133.5, median 59.9, >1 m below inner 681
19:15:01 model row 0 every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 176.9 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.1 357.4 330.1 310.6 317.0 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.6 330.2 334.8 335.8 342.9 358.7 320.7 30
19:15:01 edge flags: sea N/S/W/E 0/0/0/0, chan 192/212/217/367, water 192/424/202/470, rain total row 0 mean 2 mm vs box 7 mm
19:15:04 Manning n: channel/water 0.035, land mean 0.082
19:15:07 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 6.88 -> 4.68 mm (68% kept); solver infiltration off
19:15:16 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | cuda | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput | hazard
19:15:16 LF_STAGE=post: solver results of the solve stage (239s)
19:15:16 CUDA: t = 0 snapshot replaced by the start file (the initial state), as the CPU build writes it
19:16:52 peak wet (hmax >= 10 cm, land) 76.2 km2; largest snapshot wet area 33.1 km2; 73 snapshots
19:16:52 velocity ({'snapshots': 0, 'vmax_source': 'max of snapshots', 'dv_source': 'snapshot h x speed'}): peak speed on wet land p50/p95/max 0.00/0.00/0.00 m/s, peak dv max 0.00 m2/s, 0s
19:17:29 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_ref/out
19:18:51 peak wet (hmax >= 10 cm, land) 67.6 km2; largest snapshot wet area 37.1 km2; 37 snapshots
19:18:51 velocity ({'snapshots': 0, 'vmax_source': 'max of snapshots', 'dv_source': 'snapshot h x speed'}): peak speed on wet land p50/p95/max 0.00/0.00/0.00 m/s, peak dv max 0.00 m2/s, 0s
19:19:19 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_aug2021_proto_dm_aug2021_ref/out
19:27:34 w9 LISFLOOD-FP benchmark: jul2021_proto_dm_jul2021_ref box (128000.0, 856000.0, 206000.0, 946000.0) res 20.0 m, 18 h from 2021-07-09T08:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
19:27:34 built /home/mgeldokla/scratch/lisflood/build_cuda/lisflood (CUDA True) in 0s
19:27:34 LF_STAGE=post: probe result from the solve stage, solver not run
19:27:35 elevation: 30 tiles of 10 m
19:27:39 edges (raw DEM at RES): N: nan 0, z 28.3..553.8, median 286.5, >1 m below inner 786 | S: nan 0, z 26.4..342.4, median 161.1, >1 m below inner 620 | W: nan 0, z 83.5..357.3, median 214.7, >1 m below inner 1149 | E: nan 0, z 27.8..133.5, median 59.9, >1 m below inner 677
19:27:39 row 0 (north edge) every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 177.2 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.9 357.4 330.1 310.6 317.1 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.9 330.2 334.8 335.8 342.9 358.7 3
19:27:39 row 1 every 20th cell: 134.5 133.0 134.4 144.3 140.4 161.1 216.2 223.8 177.6 178.8 179.5 202.3 251.3 268.0 306.9 292.7 261.7 259.5 271.6 283.5 326.2 336.0 342.6 305.7 316.5 313.3 289.9 292.4 348.4 385.3 405.7 339.1 342.4 361.3 362.1 390.1 383.1 367.7 352.9 357.5 327.9 309.8 315.1 340.0 319.7 312.8 332.6 336.3 324.8 353.6 318.8 314.9 333.0 323.2 331.1 335.0 336.4 342.5 356.6 320.0 308.7 31
19:27:39 grid 4500 x 3900 = 17.55 M cells at 20 m; sea 0.0%
19:27:42 NLCD impervious: 30/30 tiles, mean 8.1% paved
19:27:43 channels: 921,400 cells burnt, mean 0.15 m (volume-equivalent)
19:27:44 crossings: 10736 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 3467 notches joined to their outlet (6854 cells)
19:28:23 LF_CHAN_ENFORCE=1: 186,378 of 959,683 channel cells lowered (mean 0.63 m, max 9.97 m, cap 10.0 m), 450 corner steps closed
19:28:58 depressions (4-connected): 380,212 cells carved (mean 0.29 m, max 4.0 m), 1298 basins deeper than the cap kept, 35s
19:28:59 LF_LOSS=cn: AMC II, mean CN 59.4 (HSG A-D + NLCD impervious)
19:29:07 w9 LISFLOOD-FP benchmark: sep2021_proto_dm_sep2021_ref box (128000.0, 856000.0, 206000.0, 946000.0) res 20.0 m, 24 h from 2021-09-01T18:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
19:29:07 built /home/mgeldokla/scratch/lisflood/build_cuda/lisflood (CUDA True) in 0s
19:29:07 LF_STAGE=post: probe result from the solve stage, solver not run
19:29:07 elevation: 30 tiles of 10 m
19:29:12 edges (raw DEM at RES): N: nan 0, z 28.3..553.8, median 286.5, >1 m below inner 786 | S: nan 0, z 26.4..342.4, median 161.1, >1 m below inner 620 | W: nan 0, z 83.5..357.3, median 214.7, >1 m below inner 1149 | E: nan 0, z 27.8..133.5, median 59.9, >1 m below inner 677
19:29:12 row 0 (north edge) every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 177.2 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.9 357.4 330.1 310.6 317.1 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.9 330.2 334.8 335.8 342.9 358.7 3
19:29:12 row 1 every 20th cell: 134.5 133.0 134.4 144.3 140.4 161.1 216.2 223.8 177.6 178.8 179.5 202.3 251.3 268.0 306.9 292.7 261.7 259.5 271.6 283.5 326.2 336.0 342.6 305.7 316.5 313.3 289.9 292.4 348.4 385.3 405.7 339.1 342.4 361.3 362.1 390.1 383.1 367.7 352.9 357.5 327.9 309.8 315.1 340.0 319.7 312.8 332.6 336.3 324.8 353.6 318.8 314.9 333.0 323.2 331.1 335.0 336.4 342.5 356.6 320.0 308.7 31
19:29:12 grid 4500 x 3900 = 17.55 M cells at 20 m; sea 0.0%
19:29:15 NLCD impervious: 30/30 tiles, mean 8.1% paved
19:29:16 channels: 921,400 cells burnt, mean 0.15 m (volume-equivalent)
19:29:16 crossings: 10736 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 3467 notches joined to their outlet (6854 cells)
19:29:55 LF_CHAN_ENFORCE=1: 186,378 of 959,683 channel cells lowered (mean 0.63 m, max 9.97 m, cap 10.0 m), 450 corner steps closed
19:30:29 depressions (4-connected): 380,212 cells carved (mean 0.29 m, max 4.0 m), 1298 basins deeper than the cap kept, 34s
19:30:30 LF_LOSS=cn: AMC II, mean CN 59.4 (HSG A-D + NLCD impervious)
19:30:48 rain: max 78 mm, mean 41 mm over 18 h; missing []
19:30:52 effective rain (CN) mean 5 mm of 41 mm (13%)
19:30:52 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
19:30:52 edges (model DEM): N: nan 0, z 26.1..553.8, median 286.4, >1 m below inner 778 | S: nan 0, z 25.1..342.4, median 161.1, >1 m below inner 617 | W: nan 0, z 82.0..357.3, median 214.7, >1 m below inner 1145 | E: nan 0, z 25.6..133.5, median 59.9, >1 m below inner 681
19:30:52 model row 0 every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 176.9 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.1 357.4 330.1 310.6 317.0 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.6 330.2 334.8 335.8 342.9 358.7 320.7 30
19:30:52 edge flags: sea N/S/W/E 0/0/0/0, chan 192/212/217/367, water 192/424/202/470, rain total row 0 mean 3 mm vs box 5 mm
19:30:55 Manning n: channel/water 0.035, land mean 0.082
19:30:58 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 5.41 -> 2.72 mm (50% kept); solver infiltration off
19:31:05 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | cuda | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput | hazard
19:31:05 LF_STAGE=post: solver results of the solve stage (226s)
19:31:06 CUDA: t = 0 snapshot replaced by the start file (the initial state), as the CPU build writes it
19:32:50 rain: max 158 mm, mean 90 mm over 24 h; missing []
19:32:55 effective rain (CN) mean 23 mm of 90 mm (25%)
19:32:55 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 24}
19:32:55 edges (model DEM): N: nan 0, z 26.1..553.8, median 286.4, >1 m below inner 778 | S: nan 0, z 25.1..342.4, median 161.1, >1 m below inner 617 | W: nan 0, z 82.0..357.3, median 214.7, >1 m below inner 1145 | E: nan 0, z 25.6..133.5, median 59.9, >1 m below inner 681
19:32:55 model row 0 every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 176.9 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.1 357.4 330.1 310.6 317.0 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.6 330.2 334.8 335.8 342.9 358.7 320.7 30
19:32:55 edge flags: sea N/S/W/E 0/0/0/0, chan 192/212/217/367, water 192/424/202/470, rain total row 0 mean 10 mm vs box 23 mm
19:32:59 Manning n: channel/water 0.035, land mean 0.082
19:33:02 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 22.84 -> 12.71 mm (56% kept); solver infiltration off
19:33:11 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 86400 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | cuda | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput | hazard
19:33:11 LF_STAGE=post: solver results of the solve stage (346s)
19:33:11 CUDA: t = 0 snapshot replaced by the start file (the initial state), as the CPU build writes it
19:34:22 w9 LISFLOOD-FP benchmark: jul2023_proto_dm_jul2023_ref box (128000.0, 856000.0, 206000.0, 946000.0) res 20.0 m, 18 h from 2023-07-14T08:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
19:34:22 built /home/mgeldokla/scratch/lisflood/build_cuda/lisflood (CUDA True) in 0s
19:34:22 peak wet (hmax >= 10 cm, land) 13.8 km2; largest snapshot wet area 6.8 km2; 37 snapshots
19:34:22 LF_STAGE=post: probe result from the solve stage, solver not run
19:34:22 velocity ({'snapshots': 0, 'vmax_source': 'max of snapshots', 'dv_source': 'snapshot h x speed'}): peak speed on wet land p50/p95/max 0.00/0.00/0.00 m/s, peak dv max 0.00 m2/s, 0s
19:34:23 elevation: 30 tiles of 10 m
19:34:27 edges (raw DEM at RES): N: nan 0, z 28.3..553.8, median 286.5, >1 m below inner 786 | S: nan 0, z 26.4..342.4, median 161.1, >1 m below inner 620 | W: nan 0, z 83.5..357.3, median 214.7, >1 m below inner 1149 | E: nan 0, z 27.8..133.5, median 59.9, >1 m below inner 677
19:34:27 row 0 (north edge) every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 177.2 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.9 357.4 330.1 310.6 317.1 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.9 330.2 334.8 335.8 342.9 358.7 3
19:34:27 row 1 every 20th cell: 134.5 133.0 134.4 144.3 140.4 161.1 216.2 223.8 177.6 178.8 179.5 202.3 251.3 268.0 306.9 292.7 261.7 259.5 271.6 283.5 326.2 336.0 342.6 305.7 316.5 313.3 289.9 292.4 348.4 385.3 405.7 339.1 342.4 361.3 362.1 390.1 383.1 367.7 352.9 357.5 327.9 309.8 315.1 340.0 319.7 312.8 332.6 336.3 324.8 353.6 318.8 314.9 333.0 323.2 331.1 335.0 336.4 342.5 356.6 320.0 308.7 31
19:34:27 grid 4500 x 3900 = 17.55 M cells at 20 m; sea 0.0%
19:34:30 NLCD impervious: 30/30 tiles, mean 8.1% paved
19:34:31 channels: 921,400 cells burnt, mean 0.15 m (volume-equivalent)
19:34:32 crossings: 10736 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 3467 notches joined to their outlet (6854 cells)
19:34:49 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_jul2021_proto_dm_jul2021_ref/out
19:35:11 LF_CHAN_ENFORCE=1: 186,378 of 959,683 channel cells lowered (mean 0.63 m, max 9.97 m, cap 10.0 m), 450 corner steps closed
19:35:45 depressions (4-connected): 380,212 cells carved (mean 0.29 m, max 4.0 m), 1298 basins deeper than the cap kept, 34s
19:35:45 LF_LOSS=cn: AMC II, mean CN 59.4 (HSG A-D + NLCD impervious)
19:37:27 rain: max 38 mm, mean 10 mm over 18 h; missing []
19:37:31 effective rain (CN) mean 1 mm of 10 mm (8%)
19:37:31 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
19:37:31 edges (model DEM): N: nan 0, z 26.1..553.8, median 286.4, >1 m below inner 778 | S: nan 0, z 25.1..342.4, median 161.1, >1 m below inner 617 | W: nan 0, z 82.0..357.3, median 214.7, >1 m below inner 1145 | E: nan 0, z 25.6..133.5, median 59.9, >1 m below inner 681
19:37:31 model row 0 every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 176.9 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.1 357.4 330.1 310.6 317.0 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.6 330.2 334.8 335.8 342.9 358.7 320.7 30
19:37:31 edge flags: sea N/S/W/E 0/0/0/0, chan 192/212/217/367, water 192/424/202/470, rain total row 0 mean 0 mm vs box 1 mm
19:37:32 peak wet (hmax >= 10 cm, land) 176.0 km2; largest snapshot wet area 111.9 km2; 49 snapshots
19:37:32 velocity ({'snapshots': 0, 'vmax_source': 'max of snapshots', 'dv_source': 'snapshot h x speed'}): peak speed on wet land p50/p95/max 0.00/0.00/0.00 m/s, peak dv max 0.00 m2/s, 0s
19:37:34 Manning n: channel/water 0.035, land mean 0.082
19:37:37 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 0.83 -> 0.51 mm (61% kept); solver infiltration off
19:37:45 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 64800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | cuda | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput | hazard
19:37:45 LF_STAGE=post: solver results of the solve stage (228s)
19:37:45 CUDA: t = 0 snapshot replaced by the start file (the initial state), as the CPU build writes it
```
