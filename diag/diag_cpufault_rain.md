# Turing diagnostics: diag_cpufault_rain

2026-12-11T07:03:56Z on compute-2-01.int.turing.wpi.edu, job 2764421, repo 0b80df68d8

## disk and quota

```
$ df -h /home/mgeldokla /home/mgeldokla/scratch /home/mgeldokla/scratch/lisflood
Filesystem                                                                                                                                                        Size  Used Avail Use% Mounted on
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/home/1c0b431a-0173-438f-85b5-1dfe3ac805cc     1.8P  1.2P  620T  66% /home
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  620T  66% /scratch
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  620T  66% /scratch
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
short* up 1-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
short* up 1-00:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
short* up 1-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
short* up 1-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
short* up 1-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
short* up 1-00:00:00 30 (null) 64+ 512000+
short* up 1-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
long up 7-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
long up 7-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
long up 7-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
long up 7-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
long up 7-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
long up 7-00:00:00 30 (null) 64+ 512000+
long up 7-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
quick up 12:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
quick up 12:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
quick up 12:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
quick up 12:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
quick up 12:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
quick up 12:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
quick up 12:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
quick up 12:00:00 30 (null) 64+ 512000+
quick up 12:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
research up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
research up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
research up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
research up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
research up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
research up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
research up infinite 24 (null) 64+ 512000+
scavenger up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
scavenger up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
scavenger up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
scavenger up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
scavenger up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
scavenger up infinite 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
scavenger up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
scavenger up infinite 31 (null) 64+ 512000+
scavenger up infinite 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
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
2762727 q_fg_W1_2m_barec_t4 long RUNNING 3:01:41 3-00:00:00 compute-2-01 N/A
2762728 q_fg_W1_2m_barec_t1 long RUNNING 3:01:41 7-00:00:00 compute-2-03 N/A
2760385 q_fg_M1_1m_p2c05blk_a4 long RUNNING 5:02:30 1-00:00:00 compute-3-05 N/A
2762729 q_diag_cpufault_mass short PENDING 0:00 30:00 (Dependency) N/A
2764420 flood_queue short PENDING 0:00 20:00 (BeginTime) N/A
2764421 q_diag_cpufault_rain short RUNNING 0:16 30:00 compute-2-01 N/A
array tasks expanded: 6, job records: 6
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2762729 short     mgeldokl      61249          0        894      59350          5       1000
        2764420 short     mgeldokl      60354          0          0      59350          5       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G down*
      1 gpu-4-14 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G draining@
      3 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G mixed-
      7 aswin-02 EPYC-7543 (null) reserved
      1 compute-2-04 EPYC-7543,AMD (null) allocated
      7 compute-2-01 EPYC-7543,AMD (null) mixed
      2 compute-3-02 EPYC-9654,AMD (null) allocated
      6 compute-3-01 EPYC-9654,AMD (null) mixed
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G mixed-
      2 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G mixed-
      3 compute-4-01 Intel,6767P (null) allocated
      4 compute-4-05 Intel,6767P (null) mixed
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G reserved
      1 gpu-5-24 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G drained
     11 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed-
      1 gpu-6-17 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G drained
     19 gpu-6-01 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed-
      1 gpu-3-01 V100 gpu:V100:10(S:0-1),gpumem:no_consume:32G drained
      1 $ sinfo -N -p short -o %N %f %G %T --noheader
$ squeue -p short -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2413510 ttjokro 173679 N/A DependencyNeverSatisfied
2589697 zhuang5 158006 N/A Dependency
2210407 zhuang5 158006 N/A DependencyNeverSatisfied
2210346 zhuang5 158006 N/A DependencyNeverSatisfied
2422034 bluitel 145721 N/A DependencyNeverSatisfied
2684774 vajagadeesh 109483 N/A DependencyNeverSatisfied
2426714 aakarande 107230 N/A DependencyNeverSatisfied
2426715 aakarande 107228 N/A Dependency
2426647 aakarande 107228 N/A DependencyNeverSatisfied
2691966 vajagadeesh 102916 N/A DependencyNeverSatisfied
2692331 vajagadeesh 102675 N/A DependencyNeverSatisfied
2694798 vajagadeesh 101007 N/A DependencyNeverSatisfied
2725937_[0-11,27-42,46-48%2] ejchocanocoralla 97007 gres/gpu:H200:1 Priority
2725947_[12-26,43-45%2] ejchocanocoralla 97003 gres/gpu:H200:1 Dependency
2725958 ejchocanocoralla 96993 N/A Dependency
2725973 ejchocanocoralla 96977 N/A Dependency
2725989 ejchocanocoralla 96972 N/A Dependency
2725993 ejchocanocoralla 96967 N/A Dependency
2725994 ejchocanocoralla 96966 N/A Dependency
2726005 ejchocanocoralla 96935 N/A Dependency
2726008 ejchocanocoralla 96932 N/A Dependency
2618167_4 rvwani 96268 gres/gpu:4 Priority
2618167_5 rvwani 93464 gres/gpu:4 Priority
2712496 mataeikachooei 84584 gres/gpu:4 Priority
2596010_11 rvwani 83404 gres/gpu:4 Priority
2727846 wzhao8 79142 gres/gpu:1,gres/gpumem:44G Priority
2618167_7 rvwani 78644 gres/gpu:4 Priority
2618167_1 rvwani 78642 gres/gpu:4 Priority
2716979_[0-5] pgundu 78500 gres/gpu:H200:1 Priority
2618870 oiguest 75085 gres/gpu:1 Dependency
2618869 oiguest 75085 gres/gpu:1 Dependency
2618868 oiguest 75085 gres/gpu:1 Dependency
2618867 oiguest 75085 gres/gpu:1 Dependency
2618866 oiguest 75085 gres/gpu:1 DependencyNeverSatisfied
2764147 dehalloran 73885 gres/gpu:L40S:1 Priority
2764146 dehalloran 73885 gres/gpu:L40S:1 Priority
2764236 dehalloran 73858 N/A Dependency
2754555 jchang2 72385 gres/gpu:1 Dependency
2754553 jchang2 72385 gres/gpu:1 Dependency
2725681_[0-19] adfield 71406 gres/gpu:A100:1 DependencyNeverSatisfied
2725682 adfield 71406 N/A DependencyNeverSatisfied
2720998 ajamali 64471 gres/gpu:H200:1 Priority
2721071 ajamali 64431 gres/gpu:H200:1 Priority
2753437 yzhao19 63236 gres/gpu:H200:1 Priority
2670686_0 rvwani 63109 gres/gpu:4 Priority
2721594 ajamali 62887 gres/gpu:H200:1 Priority
2759952_[24-79%12] cpinciroli 62493 N/A JobArrayTaskLimit
2722879 ajamali 62323 gres/gpu:H200:1 Priority
2762729 mgeldokla 61249 N/A Dependency
2724382 ajamali 61230 gres/gpu:H200:1 Priority
2764331_[4,6,8%3] cpinciroli 60935 N/A Dependency
2725017 ajamali 60923 gres/gpu:H200:1 Priority
2761901_[1] ypei 60886 N/A Dependency
2725335 ajamali 60748 gres/gpu:H200:1 Priority
2764420 mgeldokla 60354 N/A BeginTime
2726176 ajamali 60132 gres/gpu:H200:1 Priority
2726959 ajamali 59803 gres/gpu:H200:1 Priority
2727233 ajamali 59652 gres/gpu:H200:1 Priority
2731042 sbiswas 59055 gres/gpu:4 Priority
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2760423 rwang12 65727 gres/gpu:rtx_pro_6000_b:1 Nodes required for job are DOWN, DRAINED or reserved for jobs in higher priority partitions
2755315 egsmith 57706 gres/gpu:V100:1 Priority
2734378 qli7 22484 gres/gpu:A100:1 Priority
2734654 qli7 22314 gres/gpu:H200:1 Priority
2755901 dsingh1 16980 gres/gpu:1,gres/gpumem:40G Dependency
2763134 kle6 15905 gres/gpu:1 Dependency
2763135 kle6 15904 gres/gpu:1 Dependency
2764326 pbaskar 14263 gres/gpu:L40S:1 Priority
2751494_[7-11] dsingh1 1 gres/gpu:1,gres/gpumem:24G Priority
2751495 dsingh1 1 N/A Dependency
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
     16 N/A compute-4-07
     16 N/A compute-3-07
     15 N/A compute-3-08
     11 N/A gpu-5-22
     10 N/A compute-4-06
      9 N/A compute-3-03
      8 N/A compute-4-01
      6 N/A compute-3-01
      6 N/A compute-2-07
      6 N/A compute-2-05
      6 N/A compute-2-02
      5 N/A compute-4-02
      5 N/A compute-3-04
      4 gres/gpu:1 gpu-5-41
      4 gres/gpu:1 gpu-5-28
      4 gres/gpu:1 gpu-5-25
      4 gres/gpu:1 gpu-5-21
      4 N/A compute-2-01
      3 gres/gpu:1 gpu-5-44
      3 gres/gpu:1 gpu-5-27
      3 gres/gpu:1 gpu-5-23
      3 gres/gpu:1 gpu-5-22
      3 N/A compute-3-05
      2 gres/gpu:4 gpu-5-32
      2 gres/gpu:4 gpu-5-31
      2 gres/gpu:1 gpu-6-20
      2 gres/gpu:1 gpu-6-07
      2 gres/gpu:1 gpu-6-05
      2 gres/gpu:1 gpu-6-03
      2 gres/gpu:1 gpu-5-42
$ sinfo -p short -N -o %N %G %C %T --noheader
aswin-02 (null) 0/64/0/64 reserved
aswin-03 (null) 0/64/0/64 reserved
aswin-04 (null) 0/64/0/64 reserved
aswin-05 (null) 0/64/0/64 reserved
aswin-06 (null) 0/64/0/64 reserved
aswin-07 (null) 0/64/0/64 reserved
aswin-08 (null) 0/64/0/64 reserved
compute-2-01 (null) 63/1/0/64 mixed
compute-2-02 (null) 62/2/0/64 mixed
compute-2-03 (null) 60/4/0/64 mixed
compute-2-04 (null) 64/0/0/64 allocated
compute-2-05 (null) 56/8/0/64 mixed
compute-2-06 (null) 54/10/0/64 mixed
compute-2-07 (null) 56/8/0/64 mixed
compute-2-08 (null) 62/2/0/64 mixed
compute-3-01 (null) 180/12/0/192 mixed
compute-3-02 (null) 192/0/0/192 allocated
compute-3-03 (null) 86/106/0/192 mixed
compute-3-04 (null) 144/48/0/192 mixed
compute-3-05 (null) 152/40/0/192 mixed
compute-3-06 (null) 153/39/0/192 mixed
compute-3-07 (null) 192/0/0/192 allocated
compute-3-08 (null) 184/8/0/192 mixed
compute-4-01 (null) 128/0/0/128 allocated
compute-4-02 (null) 128/0/0/128 allocated
compute-4-03 (null) 128/0/0/128 allocated
compute-4-05 (null) 75/53/0/128 mixed
compute-4-06 (null) 52/76/0/128 mixed
compute-4-07 (null) 68/60/0/128 mixed
compute-4-08 (null) 94/34/0/128 mixed
gpu-3-01 gpu:V100:10(S:0-1),gpumem:no_consume:32G 0/0/80/80 drained
gpu-4-11 gpu:A100:4,gpumem:no_consume:80G 41/23/0/64 mixed-
gpu-4-12 gpu:A100:4,gpumem:no_consume:80G 41/23/0/64 mixed-
gpu-4-14 gpu:A100:4,gpumem:no_consume:80G 1/0/63/64 draining@
gpu-4-15 gpu:A100:4,gpumem:no_consume:80G 14/50/0/64 mixed-
gpu-5-11 gpu:H100:4(S:0-1),gpumem:no_consume:80G 16/112/0/128 mixed-
gpu-5-21 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 20/76/0/96 mixed-
gpu-5-22 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 62/34/0/96 mixed-
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 40/56/0/96 mixed-
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 drained
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 12/84/0/96 mixed-
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 16/80/0/96 mixed-
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 16/80/0/96 mixed-
gpu-5-28 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 14/82/0/96 mixed-
gpu-5-31 gpu:H200:8(S:0-1),gpumem:no_consume:141G 32/96/0/128 mixed-
gpu-5-32 gpu:H200:8(S:0-1),gpumem:no_consume:141G 32/96/0/128 mixed-
gpu-5-41 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 52/44/0/96 mixed-
gpu-5-42 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 8/88/0/96 mixed-
gpu-5-43 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 32/64/0/96 mixed-
gpu-5-44 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 16/80/0/96 mixed-
gpu-6-01 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-02 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-03 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-04 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-05 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-06 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-07 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 10/86/0/96 mixed-
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed-
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 34/62/0/96 mixed-
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 18/78/0/96 mixed-
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed-
gpu-6-14 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed-
gpu-6-15 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 drained
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed-
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed-
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 0/96/0/96 reserved
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 0/0/112/112 down*
```

## tail $LF_WORK/src/rain/rain.cpp

```
missing (or name refused): src/rain/rain.cpp
```

## tail $LF_WORK/src/rain/rain.h

```
missing (or name refused): src/rain/rain.h
```

## tail $LF_WORK/run_aug2021_proto_fg_W1_5m_bi2/results/res.mass

```
$ tail -n 60 /home/mgeldokla/scratch/lisflood/run_aug2021_proto_fg_W1_5m_bi2/results/res.mass
47100.060    0.9041     0.8717     50018       248950.0000   95786.0415  26.911      0.000      27.174           -0.0000      -0.0008   85816.7735
47400.185    0.9039     0.8717     50350       248250.0000   95674.9486  26.641      0.000      27.099           -0.0000      -0.0000   85813.7798
47700.329    0.9042     0.8717     50682       247400.0000   95510.3607  26.371      0.000      26.990           -0.0000      -0.0011   85810.8963
48000.492    0.9040     0.8717     51014       246675.0000   95298.2212  26.100      0.000      26.870           -0.0000      -0.0000   85808.0463
48300.673    0.9043     0.8717     51346       245525.0000   95043.7294  25.830      0.000      26.734           -0.0000      -0.0006   85805.3047
48600.873    0.9041     0.8717     51678       244600.0000   94751.8273  25.560      0.000      26.580           -0.0000      -0.0000   85802.6900
48900.188    0.9043     0.8717     52009       243400.0000   94425.4874  25.264      0.000      26.410           -0.0000      -0.0007   85800.0673
49200.425    0.9044     0.8717     52341       242450.0000   94065.7415  24.967      0.000      26.210           -0.0000      -0.0001   85797.4907
49500.680    0.9044     0.8717     52673       241750.0000   93676.2303  24.670      0.000      26.012           -0.0000      -0.0008   85795.0164
49800.047    0.9046     0.8717     53004       241150.0000   93258.6271  24.374      0.000      25.798           -0.0000      -0.0002   85792.6144
50100.329    0.9044     0.8717     53336       240475.0000   92818.3681  24.077      0.000      25.568            0.0000       0.0000   85790.2035
50400.628    0.9046     0.8717     53668       239775.0000   92359.4549  23.780      0.000      25.325           -0.0000      -0.0009   85787.8405
50700.039    0.9046     0.8717     53999       239150.0000   91888.8655  23.494      0.000      25.071            0.0000       0.0000   85785.6210
51000.369    0.9046     0.8717     54331       238250.0000   91405.1221  23.207      0.000      24.864           -0.0000      -0.0002   85783.4133
51300.715    0.9047     0.8717     54663       237475.0000   90890.9954  22.920      0.000      24.649            0.0000       0.0000   85781.2728
51600.170    0.9046     0.8717     54994       236725.0000   90369.7258  22.634      0.000      24.378           -0.0000      -0.0006   85779.1214
51900.543    0.9048     0.8717     55326       236100.0000   89840.9920  22.347      0.000      24.108           -0.0000      -0.0000   85777.0667
52200.025    0.9049     0.8717     55657       235250.0000   89310.9414  22.061      0.000      23.811            0.0000       0.0000   85775.0883
52500.425    0.9047     0.8717     55989       234325.0000   88790.6057  21.797      0.000      23.513           -0.0000      -0.0000   85773.0919
52800.839    0.9050     0.8717     56321       233400.0000   88271.7738  21.533      0.000      23.265           -0.0000      -0.0014   85771.1076
53100.359    0.9049     0.8717     56652       232525.0000   87746.7439  21.270      0.000      23.048           -0.0000      -0.0001   85769.2302
53400.797    0.9050     0.8717     56984       231800.0000   87205.7409  21.007      0.000      22.809            0.0000       0.0000   85767.3842
53700.343    0.9051     0.8717     57315       231225.0000   86663.7803  20.744      0.000      22.544           -0.0000      -0.0002   85765.5681
54000.805    0.9049     0.8717     57647       230525.0000   86123.4764  20.480      0.000      22.255            0.0000       0.0000   85763.7574
54300.374    0.9050     0.8717     57978       230000.0000   85597.7555  20.240      0.000      21.959           -0.0000      -0.0008   85762.0553
54600.858    0.9051     0.8717     58310       229375.0000   85082.9452  20.000      0.000      21.724           -0.0000      -0.0000   85760.3019
54900.449    0.9050     0.8717     58641       228675.0000   84560.7506  19.760      0.000      21.492            0.0000       0.0000   85758.6544
55200.050    0.9051     0.8717     58972       228000.0000   84043.6232  19.521      0.000      21.235           -0.0000      -0.0000   85757.0079
55500.569    0.9053     0.8717     59304       227375.0000   83527.2259  19.280      0.000      20.988            0.0000       0.0000   85755.3851
55800.192    0.9052     0.8717     59635       226800.0000   83016.9293  19.041      0.000      20.712            0.0000       0.0000   85753.8388
56100.729    0.9052     0.8717     59967       226025.0000   82524.8962  18.827      0.000      20.427           -0.0000      -0.0009   85752.2662
56400.370    0.9054     0.8717     60298       225600.0000   82048.9115  18.614      0.000      20.194            0.0000       0.0000   85750.7424
56700.019    0.9053     0.8717     60629       224925.0000   81574.0058  18.401      0.000      19.975           -0.0000      -0.0001   85749.2350
57000.583    0.9053     0.8717     60961       224400.0000   81096.2992  18.187      0.000      19.790           -0.0000      -0.0000   85747.7577
57300.252    0.9054     0.8717     61292       223675.0000   80613.6489  17.974      0.000      19.575            0.0000       0.0000   85746.3794
57600.836    0.9053     0.8717     61624       223250.0000   80135.0029  17.760      0.000      19.330           -0.0000      -0.0002   85744.9442
57900.523    0.9053     0.8717     61955       222650.0000   79672.2055  17.567      0.000      19.080           -0.0000      -0.0000   85743.5821
58200.219    0.9054     0.8717     62286       221900.0000   79226.9118  17.374      0.000      18.826            0.0000       0.0000   85742.2395
58500.827    0.9055     0.8717     62618       220900.0000   78793.0436  17.180      0.000      18.608           -0.0000      -0.0000   85740.9167
58800.539    0.9054     0.8717     62949       220325.0000   78363.1289  16.987      0.000      18.416           -0.0000      -0.0008   85739.5699
59100.260    0.9055     0.8717     63280       219775.0000   77934.6968  16.794      0.000      18.214           -0.0000      -0.0000   85738.2562
59400.895    0.9056     0.8717     63612       219475.0000   77507.7612  16.600      0.000      18.010           -0.0000      -0.0000   85737.0231
59700.633    0.9055     0.8717     63943       219150.0000   77089.9796  16.430      0.000      17.797           -0.0000      -0.0001   85735.7576
60000.379    0.9055     0.8717     64274       218400.0000   76687.9052  16.260      0.000      17.569            0.0000       0.0000   85734.5343
60300.130    0.9056     0.8717     64605       217800.0000   76299.2165  16.090      0.000      17.378            0.0000       0.0000   85733.3528
60600.795    0.9057     0.8717     64937       217300.0000   75910.8445  15.920      0.000      17.201            0.0000       0.0000   85732.1624
60900.564    0.9056     0.8717     65268       216750.0000   75529.0810  15.750      0.000      17.012           -0.0000      -0.0000   85731.0329
61200.340    0.9056     0.8717     65599       216150.0000   75150.1782  15.580      0.000      16.837            0.0000       0.0000   85729.9324
61500.125    0.9057     0.8717     65930       215575.0000   74776.6566  15.430      0.000      16.652           -0.0000      -0.0001   85728.7713
61800.824    0.9057     0.8717     66262       215000.0000   74415.9930  15.280      0.000      16.452           -0.0000      -0.0000   85727.6751
62100.618    0.9057     0.8717     66593       214550.0000   74067.8217  15.130      0.000      16.279            0.0000       0.0000   85726.5921
62400.416    0.9057     0.8717     66924       213725.0000   73717.7139  14.980      0.000      16.163           -0.0000      -0.0000   85725.4990
62700.222    0.9058     0.8717     67255       213025.0000   73363.2507  14.830      0.000      16.000            0.0000       0.0000   85724.5002
63000.035    0.9059     0.8717     67586       212425.0000   73014.5643  14.680      0.000      15.839           -0.0000      -0.0008   85723.4095
63300.764    0.9058     0.8717     67918       211975.0000   72670.6538  14.540      0.000      15.663           -0.0000      -0.0000   85722.4314
63600.595    0.9058     0.8717     68249       211425.0000   72342.1429  14.400      0.000      15.464            0.0000       0.0000   85721.4410
63900.433    0.9059     0.8717     68580       210750.0000   72024.9515  14.260      0.000      15.312            0.0000       0.0000   85720.4377
64200.279    0.9060     0.8717     68911       210325.0000   71706.4235  14.120      0.000      15.185            0.0000       0.0000   85719.4962
64500.133    0.9059     0.8717     69242       209775.0000   71388.2920  13.980      0.000      15.028           -0.0000      -0.0002   85718.5301
64800.901    0.9059     0.8717     69574       208900.0000   71074.0911  13.840      0.000      14.876           -0.0000      -0.0000   85717.5988
```

## tail $LF_WORK/run_aug2023b_proto_fg_M1_2m_bi/results/res.mass

```
$ tail -n 60 /home/mgeldokla/scratch/lisflood/run_aug2023b_proto_fg_M1_2m_bi/results/res.mass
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

## tail $LF_WORK/run_aug2021_proto_fg_W1_2m_barec/p.par

```
missing (or name refused): run_aug2021_proto_fg_W1_2m_barec/p.par
```
