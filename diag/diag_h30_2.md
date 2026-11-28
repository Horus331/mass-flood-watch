# Turing diagnostics: diag_h30_2

2026-11-28T20:32:02Z on compute-2-04.int.turing.wpi.edu, job 2608526, repo bc6808627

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
13G	/home/mgeldokla/scratch/lisflood/run_jul2023_proto_dm_jul2023_a_m1406z
13G	/home/mgeldokla/scratch/lisflood/run_sep2021_proto_dm_sep2021_a_m0121z
13G	/home/mgeldokla/scratch/lisflood/run_sep2021_proto_dm_sep2021_a_m0122z
13G	/home/mgeldokla/scratch/lisflood/run_sep2022_proto_dm_sep2022_a_m0503z
13G	/home/mgeldokla/scratch/lisflood/run_sep2022_proto_dm_sep2022_a_m0504z
14G	/home/mgeldokla/scratch/lisflood/run_aug2023b_proto_dm_aug2023b_a_m1800z
14G	/home/mgeldokla/scratch/lisflood/run_aug2026_proto_dm_aug2026_a_m0300z
14G	/home/mgeldokla/scratch/lisflood/run_sep2021_proto_dm_sep2021_a_m0120z
14G	/home/mgeldokla/scratch/lisflood/run_sep2022_proto_dm_sep2022_a_m0502z
15G	/home/mgeldokla/scratch/lisflood/run_aug2023_proto_dm_aug2023_a_m0800z
15G	/home/mgeldokla/scratch/lisflood/run_sep2021_proto_dm_sep2021_a_m0118z
15G	/home/mgeldokla/scratch/lisflood/run_sep2021_proto_dm_sep2021_ref
15G	/home/mgeldokla/scratch/lisflood/run_sep2022_proto_dm_sep2022_a_m0500z
16G	/home/mgeldokla/scratch/lisflood/run_aug2021_proto_dm_aug2021_a_m1900z
16G	/home/mgeldokla/scratch/lisflood/run_jul2021_proto_dm_jul2021_a_m0900z
16G	/home/mgeldokla/scratch/lisflood/run_jul2023_proto_dm_jul2023_a_m1400z
17G	/home/mgeldokla/scratch/lisflood/run_aug2023b_proto_dm_aug2023b_a_m1718z
17G	/home/mgeldokla/scratch/lisflood/run_aug2026_proto_dm_aug2026_a_m0218z
18G	/home/mgeldokla/scratch/lisflood/run_aug2023_proto_dm_aug2023_a_m0718z
18G	/home/mgeldokla/scratch/lisflood/run_sep2021_proto_dm_sep2021_a_m0112z
18G	/home/mgeldokla/scratch/lisflood/run_sep2022_proto_dm_sep2022_a_m0418z
19G	/home/mgeldokla/scratch/lisflood/run_aug2021_proto_dm_aug2021_a_m1818z
19G	/home/mgeldokla/scratch/lisflood/run_jul2021_proto_dm_jul2021_a_m0818z
19G	/home/mgeldokla/scratch/lisflood/run_jul2023_proto_dm_jul2023_a_m1318z
20G	/home/mgeldokla/scratch/lisflood/run_aug2023b_proto_dm_aug2023b_a_m1712z
20G	/home/mgeldokla/scratch/lisflood/run_aug2026_proto_dm_aug2026_a_m0212z
20G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_a_m1117z
20G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_a_m1118z
20G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_vp
21G	/home/mgeldokla/scratch/lisflood/run_sep2021_proto_dm_sep2021_a_m0106z
21G	/home/mgeldokla/scratch/lisflood/run_sep2022_proto_dm_sep2022_a_m0412z
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_a_m1115z
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_a_m1116z
21G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_ref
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
3.0T	/home/mgeldokla/scratch/lisflood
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
academic up 2-00:00:00 8 gpu:A30:4(S:0-1),gpumem:no_consume:24G 96 244140
academic up 2-00:00:00 8 (null) 192 1536000
short* up 1-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
short* up 1-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
short* up 1-00:00:00 2 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
short* up 1-00:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
short* up 1-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
short* up 1-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
short* up 1-00:00:00 30 (null) 64+ 512000+
short* up 1-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
short* up 1-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
long up 7-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
long up 7-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
long up 7-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
long up 7-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
long up 7-00:00:00 30 (null) 64+ 512000+
long up 7-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
long up 7-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
quick up 12:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
quick up 12:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
quick up 12:00:00 2 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
quick up 12:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
quick up 12:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
quick up 12:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
quick up 12:00:00 30 (null) 64+ 512000+
quick up 12:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
quick up 12:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
research up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
research up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
research up infinite 2 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
research up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
research up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
research up infinite 24 (null) 64+ 512000+
research up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
scavenger up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
scavenger up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
scavenger up infinite 2 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
scavenger up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
scavenger up infinite 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
scavenger up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
scavenger up infinite 31 (null) 64+ 512000+
scavenger up infinite 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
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
2608525 flood_queue short PENDING 0:00 20:00 (BeginTime) N/A
2608526 q_diag_h30_2 short RUNNING 0:20 30:00 compute-2-04 N/A
array tasks expanded: 3, job records: 3
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2600464 short     mgeldokl      83746          0      12523      70218          6       1000
        2608525 short     mgeldokl      71222          0          0      70218          5       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G reserved
      4 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G mixed-
      7 aswin-02 EPYC-7543 (null) reserved
      3 compute-2-01 EPYC-7543,AMD (null) allocated
      2 compute-2-06 EPYC-7543,AMD (null) draining@
      3 compute-2-02 EPYC-7543,AMD (null) mixed-
      6 compute-3-01 EPYC-9654,AMD (null) allocated
      2 compute-3-07 EPYC-9654,AMD (null) draining@
      1 gpu-5-12 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G down*
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G mixed-
      2 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G mixed-
      3 compute-4-01 Intel,6767P (null) allocated
      1 compute-4-02 Intel,6767P (null) allocated*
      2 compute-4-06 Intel,6767P (null) mixed
      1 compute-4-08 Intel,6767P (null) mixed-
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G drained
      3 gpu-5-23 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G allocated
      1 gpu-5-27 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G down*
      1 gpu-5-42 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G drained*
      2 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G draining@
      5 gpu-5-25 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed-
      2 gpu-6-01 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G allocated
      1 gpu-6-17 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G drained
     17 gpu-6-02 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed-
      1 gpu-3-01 V100 gpu:V100:10(S:0-1),gpumem:no_consume:32G drained
      1 $ sinfo -N -p short -o %N %f %G %T --noheader
$ squeue -p short -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2413510 ttjokro 171585 N/A DependencyNeverSatisfied
2210407 zhuang5 157578 N/A DependencyNeverSatisfied
2210346 zhuang5 157578 N/A DependencyNeverSatisfied
2422034 bluitel 147968 N/A DependencyNeverSatisfied
2426714 aakarande 107253 N/A DependencyNeverSatisfied
2426715 aakarande 107251 N/A Dependency
2426647 aakarande 107251 N/A DependencyNeverSatisfied
2523454 njjosselyn 104557 N/A Dependency
2515318 tmondal 103181 gres/gpu:1 ReqNodeNotAvail, UnavailableNodes:gpu-5-12
2515317 tmondal 103181 gres/gpu:1 ReqNodeNotAvail, UnavailableNodes:gpu-5-12
2568868 egsmith 95268 gres/gpu:1 Dependency
2568867 egsmith 95268 gres/gpu:1 Dependency
2568866 egsmith 95268 gres/gpu:1 Dependency
2568865 egsmith 95268 gres/gpu:1 Dependency
2568864 egsmith 95268 gres/gpu:1 Dependency
2568863 egsmith 95268 gres/gpu:1 Dependency
2598462_[0-1] grseyouri 92618 gres/gpu:1 DependencyNeverSatisfied
2589697 zhuang5 88212 N/A Dependency
2536516 njjosselyn 85840 N/A Dependency
2600464 mgeldokla 83746 N/A DependencyNeverSatisfied
2596010_[4-15] rvwani 77427 gres/gpu:4 Priority
2608525 mgeldokla 71222 N/A BeginTime
2608510 ajshah1 69812 N/A Dependency
2608513 ajshah1 69811 N/A Priority
2608514 ajshah1 69811 N/A Priority
2608515 ajshah1 69811 N/A Priority
2515316 tmondal 68106 gres/gpu:1 Priority
2515315 tmondal 68106 gres/gpu:1 Priority
2604949_[0-11] rvwani 64459 gres/gpu:1 Priority
2562732 kle6 57792 gres/gpu:2 Priority
2562731 kle6 57792 gres/gpu:2 Priority
2602191 zzhang18 57235 gres/gpu:H200:4 Priority
2605334 zzhang18 55376 gres/gpu:H100:4 Priority
2608489_[0-1] rnallaperumal 53976 gres/gpu:1 Priority
2608488_[2-11] rnallaperumal 53976 gres/gpu:1 Priority
2608491 rnallaperumal 53976 gres/gpu:1 Dependency
2608490 rnallaperumal 53976 gres/gpu:1 Dependency
2608503 rnallaperumal 53947 gres/gpu:1 Priority
2608502 rnallaperumal 53947 gres/gpu:1 Priority
2608508 rnallaperumal 53947 gres/gpu:1 Dependency
2608507 rnallaperumal 53947 gres/gpu:1 Dependency
2608506 rnallaperumal 53947 gres/gpu:1 Dependency
2608505 rnallaperumal 53947 gres/gpu:1 Dependency
2608504 rnallaperumal 53947 gres/gpu:1 Dependency
2607933 zzhang18 50254 gres/gpu:H100:2 Priority
2607932 zzhang18 50254 gres/gpu:H200:2 Priority
2607418 sbiswas 49701 gres/gpu:4 Priority
2607419 sbiswas 49699 gres/gpu:4 Priority
2608051 egsmith 48568 gres/gpu:1 Dependency
2608399 rganguli 45564 gres/gpu:1 Priority
2587242 tmondal 38643 gres/gpu:1 Priority
2587241 tmondal 38643 gres/gpu:1 Priority
2589466 xzeng4 33972 gres/gpu:H100:2 Priority
2601580 ajamali 31276 gres/gpu:H200:1 Priority
2601581 ajamali 31268 gres/gpu:H200:1 Priority
2601590 ajamali 31244 gres/gpu:H200:1 Priority
2606979 ajamali 25093 gres/gpu:H200:1 Priority
2606980 ajamali 25088 gres/gpu:H200:1 Priority
2606989 ajamali 25040 gres/gpu:H200:1 Priority
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2595495 zhuang5 86319 gres/gpu:H100:1,gres/gpumem:80G Nodes required for job are DOWN, DRAINED, REBOOTING or reserved for jobs in higher priority partitions
2608131_[136,142,198,201,207,21 ssedghi 13499 N/A QOSMaxMemoryPerUser
2608518 syang5 10082 N/A BeginTime
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
     18 N/A compute-4-08
     15 N/A compute-3-04
     14 N/A compute-4-06
     12 N/A compute-3-06
     12 N/A compute-3-01
     11 N/A compute-4-05
     11 N/A compute-4-01
     11 N/A compute-2-07
     10 N/A gpu-6-01
     10 N/A compute-4-02
      9 N/A gpu-6-12
      9 N/A gpu-6-07
      9 N/A gpu-6-05
      9 N/A gpu-5-26
      9 N/A gpu-5-24
      8 N/A compute-4-07
      8 N/A compute-2-03
      7 N/A gpu-6-09
      7 N/A gpu-6-08
      7 N/A compute-3-03
      7 N/A compute-2-04
      6 N/A gpu-6-20
      6 N/A gpu-5-43
      6 N/A gpu-5-25
      6 N/A compute-2-05
      6 N/A compute-2-01
      5 N/A gpu-6-19
      5 N/A gpu-6-16
      5 N/A gpu-6-15
      5 N/A gpu-6-14
$ sinfo -p short -N -o %N %G %C %T --noheader
aswin-02 (null) 0/64/0/64 reserved
aswin-03 (null) 0/64/0/64 reserved
aswin-04 (null) 0/64/0/64 reserved
aswin-05 (null) 0/64/0/64 reserved
aswin-06 (null) 0/64/0/64 reserved
aswin-07 (null) 0/64/0/64 reserved
aswin-08 (null) 0/64/0/64 reserved
compute-2-01 (null) 64/0/0/64 allocated
compute-2-02 (null) 60/4/0/64 mixed-
compute-2-03 (null) 60/4/0/64 mixed-
compute-2-04 (null) 64/0/0/64 allocated
compute-2-05 (null) 57/7/0/64 mixed-
compute-2-06 (null) 7/0/57/64 draining@
compute-2-07 (null) 64/0/0/64 allocated
compute-2-08 (null) 14/0/50/64 draining@
compute-3-01 (null) 192/0/0/192 allocated
compute-3-02 (null) 192/0/0/192 allocated
compute-3-03 (null) 192/0/0/192 allocated
compute-3-04 (null) 192/0/0/192 allocated
compute-3-05 (null) 192/0/0/192 allocated
compute-3-06 (null) 192/0/0/192 allocated
compute-3-07 (null) 32/0/160/192 draining@
compute-3-08 (null) 32/0/160/192 draining@
compute-4-01 (null) 128/0/0/128 allocated
compute-4-02 (null) 128/0/0/128 allocated*
compute-4-03 (null) 128/0/0/128 allocated
compute-4-05 (null) 128/0/0/128 allocated
compute-4-06 (null) 124/4/0/128 mixed
compute-4-07 (null) 120/8/0/128 mixed
compute-4-08 (null) 126/2/0/128 mixed-
gpu-3-01 gpu:V100:10(S:0-1),gpumem:no_consume:32G 0/0/80/80 drained
gpu-4-11 gpu:A100:4,gpumem:no_consume:80G 30/34/0/64 mixed-
gpu-4-12 gpu:A100:4,gpumem:no_consume:80G 36/28/0/64 mixed-
gpu-4-14 gpu:A100:4,gpumem:no_consume:80G 20/44/0/64 mixed-
gpu-4-15 gpu:A100:4,gpumem:no_consume:80G 24/40/0/64 mixed-
gpu-5-11 gpu:H100:4(S:0-1),gpumem:no_consume:80G 16/112/0/128 mixed-
gpu-5-12 gpu:H100:4(S:0-1),gpumem:no_consume:80G 0/0/128/128 down*
gpu-5-21 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 4/0/92/96 draining@
gpu-5-22 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 18/0/78/96 draining@
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96/0/0/96 allocated
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96/0/0/96 allocated
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 92/4/0/96 mixed-
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96/0/0/96 allocated
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 down*
gpu-5-28 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 94/2/0/96 mixed-
gpu-5-31 gpu:H200:8(S:0-1),gpumem:no_consume:141G 48/80/0/128 mixed-
gpu-5-32 gpu:H200:8(S:0-1),gpumem:no_consume:141G 64/64/0/128 mixed-
gpu-5-41 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 94/2/0/96 mixed-
gpu-5-42 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 drained*
gpu-5-43 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 90/6/0/96 mixed-
gpu-5-44 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 82/14/0/96 mixed-
gpu-6-01 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96/0/0/96 allocated
gpu-6-02 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 46/50/0/96 mixed-
gpu-6-03 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 66/30/0/96 mixed-
gpu-6-04 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 58/38/0/96 mixed-
gpu-6-05 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 94/2/0/96 mixed-
gpu-6-06 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 76/20/0/96 mixed-
gpu-6-07 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 92/4/0/96 mixed-
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 90/6/0/96 mixed-
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96/0/0/96 allocated
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 82/14/0/96 mixed-
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 58/38/0/96 mixed-
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 94/2/0/96 mixed-
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 92/4/0/96 mixed-
gpu-6-14 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 94/2/0/96 mixed-
gpu-6-15 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 84/12/0/96 mixed-
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 88/8/0/96 mixed-
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 drained
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 48/48/0/96 mixed-
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 68/28/0/96 mixed-
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 88/8/0/96 mixed-
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 0/0/96/96 drained
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 0/112/0/112 reserved
```

## sacct 2608291,2608295

```
$ sacct -P -j 2608291,2608295 --format=JobID,JobName%30,Partition,State,ExitCode,Submit,Start,End,Elapsed,MaxRSS,ReqMem,AllocTRES%60,NodeList
JobID|JobName|Partition|State|ExitCode|Submit|Start|End|Elapsed|MaxRSS|ReqMem|AllocTRES|NodeList
2608291|q_dm_sep2023_ref_post_h30_r2|short|COMPLETED|0:0|2026-11-28T19:00:55|2026-11-28T19:04:23|2026-11-28T19:27:30|00:23:07||160G|billing=8,cpu=8,mem=160G,node=1|compute-2-04
2608291.batch|batch||COMPLETED|0:0|2026-11-28T19:04:23|2026-11-28T19:04:23|2026-11-28T19:27:30|00:23:07|30532420K||cpu=8,mem=160G,node=1|compute-2-04
2608295|q_dm_sep2022_ref_post_h30_r2|short|COMPLETED|0:0|2026-11-28T19:00:55|2026-11-28T19:02:50|2026-11-28T19:17:45|00:14:55||160G|billing=8,cpu=8,mem=160G,node=1|gpu-5-41
2608295.batch|batch||COMPLETED|0:0|2026-11-28T19:02:50|2026-11-28T19:02:50|2026-11-28T19:17:45|00:14:55|17684296K||cpu=8,mem=160G,node=1|gpu-5-41
```

## work folder results/dm_sep2023_ref

```
not a folder (or name refused): results/dm_sep2023_ref
```

## tail roadflood_2608291.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/roadflood_2608291.out
-rw-rw-r-- 1 mgeldokla mgeldokla 8992 Nov 28 19:27 /home/mgeldokla/mass-flood-watch/roadflood_2608291.out
$ tail -n 60 /home/mgeldokla/mass-flood-watch/roadflood_2608291.out
19:04:35 row 1 every 20th cell: 134.5 133.0 134.4 144.3 140.4 161.1 216.2 223.8 177.6 178.8 179.5 202.3 251.3 268.0 306.9 292.7 261.7 259.5 271.6 283.5 326.2 336.0 342.6 305.7 316.5 313.3 289.9 292.4 348.4 385.3 405.7 339.1 342.4 361.3 362.1 390.1 383.1 367.7 352.9 357.5 327.9 309.8 315.1 340.0 319.7 312.8 332.6 336.3 324.8 353.6 318.8 314.9 333.0 323.2 331.1 335.0 336.4 342.5 356.6 320.0 308.7 31
19:04:35 grid 4500 x 3900 = 17.55 M cells at 20 m; sea 0.0%
19:04:38 NLCD impervious: 30/30 tiles, mean 8.1% paved
19:04:39 channels: 921,400 cells burnt, mean 0.15 m (volume-equivalent)
19:04:40 crossings: 10736 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 3467 notches joined to their outlet (6854 cells)
19:05:24 LF_CHAN_ENFORCE=1: 186,378 of 959,683 channel cells lowered (mean 0.63 m, max 9.97 m, cap 10.0 m), 450 corner steps closed
19:06:06 depressions (4-connected): 380,212 cells carved (mean 0.29 m, max 4.0 m), 1298 basins deeper than the cap kept, 41s
19:06:06 LF_LOSS=cn: AMC II, mean CN 59.4 (HSG A-D + NLCD impervious)
19:09:42 rain: max 198 mm, mean 38 mm over 36 h; missing []
19:09:51 effective rain (CN) mean 7 mm of 38 mm (18%)
19:09:51 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 36}
19:09:51 edges (model DEM): N: nan 0, z 26.1..553.8, median 286.4, >1 m below inner 778 | S: nan 0, z 25.1..342.4, median 161.1, >1 m below inner 617 | W: nan 0, z 82.0..357.3, median 214.7, >1 m below inner 1145 | E: nan 0, z 25.6..133.5, median 59.9, >1 m below inner 681
19:09:51 model row 0 every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 176.9 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.1 357.4 330.1 310.6 317.0 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.6 330.2 334.8 335.8 342.9 358.7 320.7 30
19:09:51 edge flags: sea N/S/W/E 0/0/0/0, chan 192/212/217/367, water 192/424/202/470, rain total row 0 mean 6 mm vs box 7 mm
19:09:54 Manning n: channel/water 0.035, land mean 0.082
19:09:58 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 6.97 -> 4.4 mm (63% kept); solver infiltration off
19:10:11 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 129600 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | cuda | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput | hazard
19:10:11 LF_STAGE=post: solver results of the solve stage (435s)
19:10:11 CUDA: t = 0 snapshot replaced by the start file (the initial state), as the CPU build writes it
19:16:52 peak wet (hmax >= 10 cm, land) 76.2 km2; largest snapshot wet area 33.1 km2; 73 snapshots
19:16:52 velocity ({'snapshots': 0, 'vmax_source': 'max of snapshots', 'dv_source': 'snapshot h x speed'}): peak speed on wet land p50/p95/max 0.00/0.00/0.00 m/s, peak dv max 0.00 m2/s, 0s
19:17:29 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_ref/out

real	12m58.774s
user	9m28.472s
sys	3m6.779s
 "made": "2026-11-28 19:26",
 "prototype_runtime_s": 530.2
}
wrote results/dm_sep2023_ref
dump results/dm_sep2023_ref/seg.json 45099 in-box segments, 134 at P >= 0.5
h30.json 2662 segments, 135 with >= 1 h
clearing stale rebase state
Created autostash: c43ec9cc5
Auto-merging docs/site/data/forecast_status.json
CONFLICT (content): Merge conflict in docs/site/data/forecast_status.json
error: could not apply a80bcbeab... Forecast forecast_d3 2026-11-27T12Z: whole District 3 at 20 m on Turing, shadow run (23 likely, 10 possible)
hint: Resolve all conflicts manually, mark them as resolved with
hint: "git add/rm <conflicted_files>", then run "git rebase --continue".
hint: You can instead skip this commit: run "git rebase --skip".
hint: To abort and get back to the state before "git rebase", run "git rebase --abort".
hint: Disable this message with "git config set advice.mergeConflict false"
Could not apply a80bcbeab... # Forecast forecast_d3 2026-11-27T12Z: whole District 3 at 20 m on Turing, shadow run (23 likely, 10 possible)
error: Pulling is not possible because you have unmerged files.
hint: Fix them up in the work tree, and then use 'git add/rm <file>'
hint: as appropriate to mark resolution and make a commit.
fatal: Exiting because of an unresolved conflict.
error: Pulling is not possible because you have unmerged files.
hint: Fix them up in the work tree, and then use 'git add/rm <file>'
hint: as appropriate to mark resolution and make a commit.
fatal: Exiting because of an unresolved conflict.
error: Pulling is not possible because you have unmerged files.
hint: Fix them up in the work tree, and then use 'git add/rm <file>'
hint: as appropriate to mark resolution and make a commit.
fatal: Exiting because of an unresolved conflict.
error: Pulling is not possible because you have unmerged files.
hint: Fix them up in the work tree, and then use 'git add/rm <file>'
hint: as appropriate to mark resolution and make a commit.
fatal: Exiting because of an unresolved conflict.
push failed
```

## tail roadflood_2608295.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/roadflood_2608295.out
-rw-rw-r-- 1 mgeldokla mgeldokla 8926 Nov 28 19:17 /home/mgeldokla/mass-flood-watch/roadflood_2608295.out
$ tail -n 60 /home/mgeldokla/mass-flood-watch/roadflood_2608295.out
19:03:14 row 1 every 20th cell: 134.5 133.0 134.4 144.3 140.4 161.1 216.2 223.8 177.6 178.8 179.5 202.3 251.3 268.0 306.9 292.7 261.7 259.5 271.6 283.5 326.2 336.0 342.6 305.7 316.5 313.3 289.9 292.4 348.4 385.3 405.7 339.1 342.4 361.3 362.1 390.1 383.1 367.7 352.9 357.5 327.9 309.8 315.1 340.0 319.7 312.8 332.6 336.3 324.8 353.6 318.8 314.9 333.0 323.2 331.1 335.0 336.4 342.5 356.6 320.0 308.7 31
19:03:14 grid 4500 x 3900 = 17.55 M cells at 20 m; sea 0.0%
19:03:18 NLCD impervious: 30/30 tiles, mean 8.1% paved
19:03:20 channels: 921,400 cells burnt, mean 0.15 m (volume-equivalent)
19:03:20 crossings: 10736 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 3467 notches joined to their outlet (6854 cells)
19:03:57 LF_CHAN_ENFORCE=1: 186,378 of 959,683 channel cells lowered (mean 0.63 m, max 9.97 m, cap 10.0 m), 450 corner steps closed
19:04:28 depressions (4-connected): 380,212 cells carved (mean 0.29 m, max 4.0 m), 1298 basins deeper than the cap kept, 31s
19:04:29 LF_LOSS=cn: AMC II, mean CN 59.4 (HSG A-D + NLCD impervious)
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
19:09:39 peak wet (hmax >= 10 cm, land) 11.7 km2; largest snapshot wet area 5.1 km2; 37 snapshots
19:09:40 velocity ({'snapshots': 0, 'vmax_source': 'max of snapshots', 'dv_source': 'snapshot h x speed'}): peak speed on wet land p50/p95/max 0.00/0.00/0.00 m/s, peak dv max 0.00 m2/s, 0s
19:10:02 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_sep2022_proto_dm_sep2022_ref/out

real	7m2.867s
user	5m7.390s
sys	1m23.207s
 "made": "2026-11-28 19:16",
 "prototype_runtime_s": 383.5
}
wrote results/dm_sep2022_ref
dump results/dm_sep2022_ref/seg.json 45099 in-box segments, 19 at P >= 0.5
h30.json 903 segments, 8 with >= 1 h
clearing stale rebase state
Created autostash: 6cb5210f5
Auto-merging docs/site/data/forecast_status.json
CONFLICT (content): Merge conflict in docs/site/data/forecast_status.json
error: could not apply a80bcbeab... Forecast forecast_d3 2026-11-27T12Z: whole District 3 at 20 m on Turing, shadow run (23 likely, 10 possible)
hint: Resolve all conflicts manually, mark them as resolved with
hint: "git add/rm <conflicted_files>", then run "git rebase --continue".
hint: You can instead skip this commit: run "git rebase --skip".
hint: To abort and get back to the state before "git rebase", run "git rebase --abort".
hint: Disable this message with "git config set advice.mergeConflict false"
Could not apply a80bcbeab... # Forecast forecast_d3 2026-11-27T12Z: whole District 3 at 20 m on Turing, shadow run (23 likely, 10 possible)
error: Pulling is not possible because you have unmerged files.
hint: Fix them up in the work tree, and then use 'git add/rm <file>'
hint: as appropriate to mark resolution and make a commit.
fatal: Exiting because of an unresolved conflict.
error: Pulling is not possible because you have unmerged files.
hint: Fix them up in the work tree, and then use 'git add/rm <file>'
hint: as appropriate to mark resolution and make a commit.
fatal: Exiting because of an unresolved conflict.
error: Pulling is not possible because you have unmerged files.
hint: Fix them up in the work tree, and then use 'git add/rm <file>'
hint: as appropriate to mark resolution and make a commit.
fatal: Exiting because of an unresolved conflict.
error: Pulling is not possible because you have unmerged files.
hint: Fix them up in the work tree, and then use 'git add/rm <file>'
hint: as appropriate to mark resolution and make a commit.
fatal: Exiting because of an unresolved conflict.
push failed
```
