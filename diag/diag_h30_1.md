# Turing diagnostics: diag_h30_1

2026-11-28T18:31:12Z on compute-2-07.int.turing.wpi.edu, job 2608189, repo bb8f8dadd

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
39G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026112812_m0
39G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026112812_m1
39G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026112812_m2
39G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026112812_m3
39G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026112812_m5
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026112812_m4
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026112812_m6
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026112812_m7
41G	/home/mgeldokla/scratch/lisflood/inlets_v1
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_any
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_t2
$ du -sh /home/mgeldokla/scratch/lisflood
3.2T	/home/mgeldokla/scratch/lisflood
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
short* up 1-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
short* up 1-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
short* up 1-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
short* up 1-00:00:00 30 (null) 64+ 512000+
short* up 1-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
long up 7-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
long up 7-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
long up 7-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
long up 7-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
long up 7-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
long up 7-00:00:00 30 (null) 64+ 512000+
long up 7-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
quick up 12:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
quick up 12:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
quick up 12:00:00 2 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
quick up 12:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
quick up 12:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
quick up 12:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
quick up 12:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
quick up 12:00:00 30 (null) 64+ 512000+
quick up 12:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
research up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
research up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
research up infinite 2 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
research up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
research up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
research up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
research up infinite 24 (null) 64+ 512000+
scavenger up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
scavenger up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
scavenger up infinite 2 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
scavenger up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
scavenger up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
scavenger up infinite 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
scavenger up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
scavenger up infinite 31 (null) 64+ 512000+
scavenger up infinite 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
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
2600464 q_dm_sep2022_vp_post short PENDING 0:00 6:00:00 (DependencyNeverSatisfied) N/A
2608188 flood_queue short PENDING 0:00 20:00 (BeginTime) N/A
2607744_7 q_fcd3_forecast_d3_2026112812_post short RUNNING 1:15:44 8:00:00 compute-3-04 N/A
2607744_0 q_fcd3_forecast_d3_2026112812_post short RUNNING 1:15:45 8:00:00 compute-2-05 N/A
2607744_1 q_fcd3_forecast_d3_2026112812_post short RUNNING 1:15:45 8:00:00 compute-2-05 N/A
2607744_2 q_fcd3_forecast_d3_2026112812_post short RUNNING 1:15:45 8:00:00 compute-2-04 N/A
2607744_3 q_fcd3_forecast_d3_2026112812_post short RUNNING 1:15:45 8:00:00 compute-2-04 N/A
2607744_4 q_fcd3_forecast_d3_2026112812_post short RUNNING 1:15:45 8:00:00 compute-4-01 N/A
2607744_5 q_fcd3_forecast_d3_2026112812_post short RUNNING 1:15:45 8:00:00 compute-4-02 N/A
2607744_6 q_fcd3_forecast_d3_2026112812_post short RUNNING 1:15:45 8:00:00 compute-4-06 N/A
2608189 q_diag_h30_1 short RUNNING 0:20 30:00 compute-2-07 N/A
array tasks expanded: 11, job records: 11
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2600464 short     mgeldokl      83151          0      11928      70218          6       1000
        2608188 short     mgeldokl      71222          0          0      70218          5       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G reserved
      4 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G mixed-
      7 aswin-02 EPYC-7543 (null) allocated
      4 compute-2-01 EPYC-7543,AMD (null) allocated
      2 compute-2-06 EPYC-7543,AMD (null) draining@
      2 compute-2-02 EPYC-7543,AMD (null) mixed-
      6 compute-3-01 EPYC-9654,AMD (null) allocated
      2 compute-3-07 EPYC-9654,AMD (null) draining@
      1 gpu-5-12 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G down*
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G mixed-
      2 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G mixed-
      5 compute-4-01 Intel,6767P (null) allocated
      2 compute-4-06 Intel,6767P (null) mixed-
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G drained
      1 gpu-5-27 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G down*
      1 gpu-5-42 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G draining
      2 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G draining@
      8 gpu-5-23 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed-
      2 gpu-6-15 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G allocated
      1 gpu-6-17 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G drained
     17 gpu-6-01 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed-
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
2523454 njjosselyn 103962 N/A Dependency
2515318 tmondal 103181 gres/gpu:1 ReqNodeNotAvail, UnavailableNodes:gpu-5-12
2515317 tmondal 103181 gres/gpu:1 ReqNodeNotAvail, UnavailableNodes:gpu-5-12
2568868 egsmith 94673 gres/gpu:1 Dependency
2568867 egsmith 94673 gres/gpu:1 Dependency
2568866 egsmith 94673 gres/gpu:1 Dependency
2568865 egsmith 94673 gres/gpu:1 Dependency
2568864 egsmith 94673 gres/gpu:1 Dependency
2568863 egsmith 94673 gres/gpu:1 Dependency
2598462_[0-1] grseyouri 92022 gres/gpu:1 DependencyNeverSatisfied
2589697 zhuang5 87617 N/A Dependency
2536516 njjosselyn 85245 N/A Dependency
2600464 mgeldokla 83151 N/A DependencyNeverSatisfied
2596010_[4-15] rvwani 76832 gres/gpu:4 Priority
2608188 mgeldokla 71222 N/A BeginTime
2607798 ajshah1 70452 N/A Dependency
2608179 jchang2 70245 gres/gpu:1,gres/gpumem:80G Priority
2608178 jchang2 70245 gres/gpu:1,gres/gpumem:80G Priority
2515316 tmondal 67510 gres/gpu:1 Priority
2515315 tmondal 67510 gres/gpu:1 Priority
2604949_[0-11] rvwani 63863 gres/gpu:1 Priority
2562732 kle6 57196 gres/gpu:2 Priority
2562731 kle6 57196 gres/gpu:2 Priority
2607762_[1-3] pgundu 57089 gres/gpu:L40S:1 Dependency
2602191 zzhang18 56639 gres/gpu:H200:4 Priority
2605334 zzhang18 54780 gres/gpu:H100:4 Priority
2608180 ejkaba 54062 gres/gpu:1,gres/gpumem:80G Priority
2608186 rnallaperumal 53914 gres/gpu:1 Priority
2607933 zzhang18 49659 gres/gpu:H100:2 Priority
2607932 zzhang18 49659 gres/gpu:H200:2 Priority
2607418 sbiswas 49105 gres/gpu:4 Priority
2607419 sbiswas 49104 gres/gpu:4 Priority
2608051 egsmith 47973 gres/gpu:1 Dependency
2587242 tmondal 38048 gres/gpu:1 Priority
2587241 tmondal 38048 gres/gpu:1 Priority
2589466 xzeng4 33376 gres/gpu:H100:2 Priority
2601416 ajamali 31769 gres/gpu:H200:1 Priority
2601427 ajamali 31741 gres/gpu:H200:1 Priority
2601557 ajamali 30898 gres/gpu:H200:1 Priority
2601580 ajamali 30681 gres/gpu:H200:1 Priority
2601581 ajamali 30672 gres/gpu:H200:1 Priority
2601590 ajamali 30649 gres/gpu:H200:1 Priority
2606979 ajamali 24498 gres/gpu:H200:1 Priority
2606980 ajamali 24493 gres/gpu:H200:1 Priority
2606989 ajamali 24445 gres/gpu:H200:1 Priority
2607061 ajamali 23954 gres/gpu:H200:1 Priority
2598191 oiguest 21617 gres/gpu:1 Dependency
2603222 ialjadani 19586 N/A Priority
2603223 ialjadani 19586 N/A Priority
2605889 njjosselyn 18106 N/A Dependency
2605888 njjosselyn 18106 gres/gpu:1 Dependency
2605886 njjosselyn 18106 gres/gpu:1 Dependency
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2595495 zhuang5 85724 gres/gpu:H100:1,gres/gpumem:80G Nodes required for job are DOWN, DRAINED, REBOOTING or reserved for jobs in higher priority partitions
2608131_[67-68,70-71,136,142,19 ssedghi 12904 N/A QOSMaxMemoryPerUser
2608174 syang5 10090 N/A BeginTime
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
     18 N/A compute-4-08
     16 N/A compute-4-01
     15 N/A compute-3-04
     12 N/A compute-3-06
     12 N/A compute-3-01
     11 N/A compute-4-06
     11 N/A compute-4-05
     11 N/A compute-2-07
     10 N/A gpu-6-19
     10 N/A gpu-6-15
     10 N/A compute-4-02
      9 N/A gpu-6-12
      9 N/A gpu-6-07
      9 N/A compute-4-07
      8 N/A gpu-5-43
      8 N/A gpu-5-26
      8 N/A gpu-5-24
      8 N/A compute-2-03
      7 N/A gpu-6-20
      7 N/A gpu-6-18
      7 N/A gpu-6-14
      7 N/A compute-3-03
      6 N/A gpu-5-32
      6 N/A gpu-5-25
      6 N/A compute-2-05
      6 N/A compute-2-04
      6 N/A compute-2-01
      5 N/A gpu-6-16
      5 N/A gpu-5-23
      5 N/A compute-2-02
$ sinfo -p short -N -o %N %G %C %T --noheader
aswin-02 (null) 64/0/0/64 allocated
aswin-03 (null) 64/0/0/64 allocated
aswin-04 (null) 64/0/0/64 allocated
aswin-05 (null) 64/0/0/64 allocated
aswin-06 (null) 64/0/0/64 allocated
aswin-07 (null) 64/0/0/64 allocated
aswin-08 (null) 64/0/0/64 allocated
compute-2-01 (null) 64/0/0/64 allocated
compute-2-02 (null) 60/4/0/64 mixed-
compute-2-03 (null) 64/0/0/64 allocated
compute-2-04 (null) 64/0/0/64 allocated
compute-2-05 (null) 61/3/0/64 mixed-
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
compute-4-02 (null) 128/0/0/128 allocated
compute-4-03 (null) 128/0/0/128 allocated
compute-4-05 (null) 128/0/0/128 allocated
compute-4-06 (null) 124/4/0/128 mixed-
compute-4-07 (null) 128/0/0/128 allocated
compute-4-08 (null) 126/2/0/128 mixed-
gpu-3-01 gpu:V100:10(S:0-1),gpumem:no_consume:32G 0/0/80/80 drained
gpu-4-11 gpu:A100:4,gpumem:no_consume:80G 36/28/0/64 mixed-
gpu-4-12 gpu:A100:4,gpumem:no_consume:80G 36/28/0/64 mixed-
gpu-4-14 gpu:A100:4,gpumem:no_consume:80G 20/44/0/64 mixed-
gpu-4-15 gpu:A100:4,gpumem:no_consume:80G 24/40/0/64 mixed-
gpu-5-11 gpu:H100:4(S:0-1),gpumem:no_consume:80G 32/96/0/128 mixed-
gpu-5-12 gpu:H100:4(S:0-1),gpumem:no_consume:80G 0/0/128/128 down*
gpu-5-21 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 4/0/92/96 draining@
gpu-5-22 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 18/0/78/96 draining@
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 92/4/0/96 mixed-
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 92/4/0/96 mixed-
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 92/4/0/96 mixed-
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 92/4/0/96 mixed-
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 down*
gpu-5-28 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 94/2/0/96 mixed-
gpu-5-31 gpu:H200:8(S:0-1),gpumem:no_consume:141G 56/72/0/128 mixed-
gpu-5-32 gpu:H200:8(S:0-1),gpumem:no_consume:141G 112/16/0/128 mixed-
gpu-5-41 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 92/4/0/96 mixed-
gpu-5-42 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 72/0/24/96 draining
gpu-5-43 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 92/4/0/96 mixed-
gpu-5-44 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 82/14/0/96 mixed-
gpu-6-01 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 92/4/0/96 mixed-
gpu-6-02 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 90/6/0/96 mixed-
gpu-6-03 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 58/38/0/96 mixed-
gpu-6-04 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 58/38/0/96 mixed-
gpu-6-05 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 60/36/0/96 mixed-
gpu-6-06 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 56/40/0/96 mixed-
gpu-6-07 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 92/4/0/96 mixed-
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 58/38/0/96 mixed-
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 72/24/0/96 mixed-
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 94/2/0/96 mixed-
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 58/38/0/96 mixed-
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 94/2/0/96 mixed-
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 92/4/0/96 mixed-
gpu-6-14 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 90/6/0/96 mixed-
gpu-6-15 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96/0/0/96 allocated
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 88/8/0/96 mixed-
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 drained
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96/0/0/96 allocated
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 88/8/0/96 mixed-
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 92/4/0/96 mixed-
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 0/0/96/96 drained
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 0/112/0/112 reserved
```

## sacct 2607843,2607847

```
$ sacct -P -j 2607843,2607847 --format=JobID,JobName%30,Partition,State,ExitCode,Submit,Start,End,Elapsed,MaxRSS,ReqMem,AllocTRES%60,NodeList
JobID|JobName|Partition|State|ExitCode|Submit|Start|End|Elapsed|MaxRSS|ReqMem|AllocTRES|NodeList
2607843|q_dm_sep2023_ref_post_h30|short|COMPLETED|0:0|2026-11-28T16:29:26|2026-11-28T16:29:46|2026-11-28T16:54:53|00:25:07||160G|billing=8,cpu=8,mem=160G,node=1|compute-2-03
2607843.batch|batch||COMPLETED|0:0|2026-11-28T16:29:46|2026-11-28T16:29:46|2026-11-28T16:54:53|00:25:07|31343948K||cpu=8,mem=160G,node=1|compute-2-03
2607847|q_dm_sep2022_ref_post_h30|short|COMPLETED|0:0|2026-11-28T16:29:26|2026-11-28T16:29:46|2026-11-28T16:48:55|00:19:09||160G|billing=8,cpu=8,mem=160G,node=1|compute-2-05
2607847.batch|batch||COMPLETED|0:0|2026-11-28T16:29:46|2026-11-28T16:29:46|2026-11-28T16:48:55|00:19:09|17264364K||cpu=8,mem=160G,node=1|compute-2-05
```

## tail roadflood_2607843.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/roadflood_2607843.out
-rw-rw-r-- 1 mgeldokla mgeldokla 8898 Nov 28 16:54 /home/mgeldokla/mass-flood-watch/roadflood_2607843.out
$ tail -n 60 /home/mgeldokla/mass-flood-watch/roadflood_2607843.out
16:38:09 CUDA: t = 0 snapshot replaced by the start file (the initial state), as the CPU build writes it
16:44:35 peak wet (hmax >= 10 cm, land) 76.2 km2; largest snapshot wet area 33.1 km2; 73 snapshots
16:44:35 velocity ({'snapshots': 0, 'vmax_source': 'max of snapshots', 'dv_source': 'snapshot h x speed'}): peak speed on wet land p50/p95/max 0.00/0.00/0.00 m/s, peak dv max 0.00 m2/s, 0s
16:45:11 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_ref/out

real	15m20.460s
user	9m11.632s
sys	3m1.462s
 "made": "2026-11-28 16:53",
 "prototype_runtime_s": 515.5
}
wrote results/dm_sep2023_ref
dump results/dm_sep2023_ref/seg.json 45099 in-box segments, 134 at P >= 0.5
h30.json 2662 segments, 135 with >= 1 h
fatal: It seems that there is already a rebase-merge directory, and
I wonder if you are in the middle of another rebase.  If that is the
case, please try
	git rebase (--continue | --abort | --skip)
If that is not the case, please
	rm -fr ".git/rebase-merge"
and run me again.  I am stopping in case you still have something
valuable there.

fatal: It seems that there is already a rebase-merge directory, and
I wonder if you are in the middle of another rebase.  If that is the
case, please try
	git rebase (--continue | --abort | --skip)
If that is not the case, please
	rm -fr ".git/rebase-merge"
and run me again.  I am stopping in case you still have something
valuable there.

fatal: It seems that there is already a rebase-merge directory, and
I wonder if you are in the middle of another rebase.  If that is the
case, please try
	git rebase (--continue | --abort | --skip)
If that is not the case, please
	rm -fr ".git/rebase-merge"
and run me again.  I am stopping in case you still have something
valuable there.

fatal: It seems that there is already a rebase-merge directory, and
I wonder if you are in the middle of another rebase.  If that is the
case, please try
	git rebase (--continue | --abort | --skip)
If that is not the case, please
	rm -fr ".git/rebase-merge"
and run me again.  I am stopping in case you still have something
valuable there.

fatal: It seems that there is already a rebase-merge directory, and
I wonder if you are in the middle of another rebase.  If that is the
case, please try
	git rebase (--continue | --abort | --skip)
If that is not the case, please
	rm -fr ".git/rebase-merge"
and run me again.  I am stopping in case you still have something
valuable there.

push failed
```

## tail roadflood_2607847.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/roadflood_2607847.out
-rw-rw-r-- 1 mgeldokla mgeldokla 8892 Nov 28 16:48 /home/mgeldokla/mass-flood-watch/roadflood_2607847.out
$ tail -n 60 /home/mgeldokla/mass-flood-watch/roadflood_2607847.out
16:36:06 CUDA: t = 0 snapshot replaced by the start file (the initial state), as the CPU build writes it
16:39:29 peak wet (hmax >= 10 cm, land) 11.7 km2; largest snapshot wet area 5.1 km2; 37 snapshots
16:39:29 velocity ({'snapshots': 0, 'vmax_source': 'max of snapshots', 'dv_source': 'snapshot h x speed'}): peak speed on wet land p50/p95/max 0.00/0.00/0.00 m/s, peak dv max 0.00 m2/s, 0s
16:39:55 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_sep2022_proto_dm_sep2022_ref/out

real	10m5.049s
user	5m31.880s
sys	1m36.352s
 "made": "2026-11-28 16:47",
 "prototype_runtime_s": 480.9
}
wrote results/dm_sep2022_ref
dump results/dm_sep2022_ref/seg.json 45099 in-box segments, 12 at P >= 0.5
h30.json 797 segments, 6 with >= 1 h
fatal: It seems that there is already a rebase-merge directory, and
I wonder if you are in the middle of another rebase.  If that is the
case, please try
	git rebase (--continue | --abort | --skip)
If that is not the case, please
	rm -fr ".git/rebase-merge"
and run me again.  I am stopping in case you still have something
valuable there.

fatal: It seems that there is already a rebase-merge directory, and
I wonder if you are in the middle of another rebase.  If that is the
case, please try
	git rebase (--continue | --abort | --skip)
If that is not the case, please
	rm -fr ".git/rebase-merge"
and run me again.  I am stopping in case you still have something
valuable there.

fatal: It seems that there is already a rebase-merge directory, and
I wonder if you are in the middle of another rebase.  If that is the
case, please try
	git rebase (--continue | --abort | --skip)
If that is not the case, please
	rm -fr ".git/rebase-merge"
and run me again.  I am stopping in case you still have something
valuable there.

fatal: It seems that there is already a rebase-merge directory, and
I wonder if you are in the middle of another rebase.  If that is the
case, please try
	git rebase (--continue | --abort | --skip)
If that is not the case, please
	rm -fr ".git/rebase-merge"
and run me again.  I am stopping in case you still have something
valuable there.

fatal: It seems that there is already a rebase-merge directory, and
I wonder if you are in the middle of another rebase.  If that is the
case, please try
	git rebase (--continue | --abort | --skip)
If that is not the case, please
	rm -fr ".git/rebase-merge"
and run me again.  I am stopping in case you still have something
valuable there.

push failed
```
