# Turing diagnostics: lat1_diag_2212

2026-12-22T17:50:43Z on compute-2-08.int.turing.wpi.edu, job 2813537, repo 2cb7e4fd8f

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
timeout: failed to run command ‘quota’: Permission denied
$ bash -c du -sh /home/mgeldokla/scratch/lisflood/* 2>/dev/null | sort -h | tail -n 50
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
26G	/home/mgeldokla/scratch/lisflood/design_v2
26G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_a_m1106z
26G	/home/mgeldokla/scratch/lisflood/vol1s2_v1
27G	/home/mgeldokla/scratch/lisflood/loso_v1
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
11T	/home/mgeldokla/scratch/lisflood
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
short* up 1-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
short* up 1-00:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
short* up 1-00:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
short* up 1-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
short* up 1-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
short* up 1-00:00:00 30 (null) 64+ 512000+
short* up 1-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
short* up 1-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
long up 7-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
long up 7-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
long up 7-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
long up 7-00:00:00 30 (null) 64+ 512000+
long up 7-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
long up 7-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
quick up 12:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
quick up 12:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
quick up 12:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
quick up 12:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
quick up 12:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
quick up 12:00:00 30 (null) 64+ 512000+
quick up 12:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
quick up 12:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
research up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
research up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
research up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
research up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
research up infinite 24 (null) 64+ 512000+
research up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
scavenger up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
scavenger up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
scavenger up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
scavenger up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
scavenger up infinite 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
scavenger up infinite 31 (null) 64+ 512000+
scavenger up infinite 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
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
2813230 mfw_guard short PENDING 0:00 15:00 (BeginTime) N/A
2813535 flood_queue short PENDING 0:00 45:00 (BeginTime) N/A
2813537 q_lat1_diag_2212 short RUNNING 1:17 30:00 compute-2-08 N/A
array tasks expanded: 3, job records: 3
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2813230 short     mgeldokl      58414          0        716      56694          5       1000
        2813535 short     mgeldokl      57701          0          3      56694          5       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G reserved
      2 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G allocated
      2 gpu-4-14 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G mixed-
      7 aswin-02 EPYC-7543 (null) reserved
      3 compute-2-01 EPYC-7543,AMD (null) allocated
      1 compute-2-02 EPYC-7543,AMD (null) allocated@
      2 compute-2-05 EPYC-7543,AMD (null) mixed-
      2 compute-2-04 EPYC-7543,AMD (null) mixed@
      8 compute-3-01 EPYC-9654,AMD (null) mixed@
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G mixed-
      2 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G mixed-
      3 compute-4-03 Intel,6767P (null) allocated
      1 compute-4-02 Intel,6767P (null) mixed-
      3 compute-4-01 Intel,6767P (null) mixed@
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G down*
      1 gpu-5-43 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G down*
      1 gpu-5-25 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G drained
      8 gpu-5-22 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed-
      2 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed@
      1 gpu-6-17 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G drained
     16 gpu-6-01 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed-
      3 gpu-6-02 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed@
      1 $ sinfo -N -p short -o %N %f %G %T --noheader
$ squeue -p short -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2589697 zhuang5 158956 N/A Dependency
2782318 egsmith 99684 gres/gpu:1 Dependency
2782317 egsmith 99684 gres/gpu:1 Dependency
2782316 egsmith 99684 gres/gpu:1 Dependency
2782315 egsmith 99684 gres/gpu:1 Dependency
2782306 egsmith 99684 gres/gpu:1 Dependency
2782305 egsmith 99684 gres/gpu:1 Dependency
2782304 egsmith 99684 gres/gpu:1 Dependency
2782303 egsmith 99684 gres/gpu:1 Dependency
2792126_[0-7,9-11] rvwani 94479 gres/gpu:4 QOSMaxGRESPerUser
2813390 asandhu 72157 gres/gpu:1 BeginTime
2813483 vajagadeesh 70711 N/A Dependency
2808603_[1-19%5] yzhao19 66277 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G QOSMaxGRESPerUser
2808604 yzhao19 66276 N/A Dependency
2808691 mataeikachooei 64814 gres/gpu:1 QOSMaxGRESPerUser
2808692 mataeikachooei 64814 gres/gpu:1 QOSMaxGRESPerUser
2808693 mataeikachooei 64814 gres/gpu:1 QOSMaxGRESPerUser
2812784_14 yzhao19 62099 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G Dependency
2812784_13 yzhao19 62099 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G Dependency
2812784_12 yzhao19 62099 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G Dependency
2812784_11 yzhao19 62099 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G Dependency
2812784_10 yzhao19 62099 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G Dependency
2812784_9 yzhao19 62099 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G JobArrayTaskLimit
2812784_8 yzhao19 62099 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G JobArrayTaskLimit
2812789 yzhao19 62099 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G Dependency
2812788 yzhao19 62099 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G Dependency
2812787 yzhao19 62099 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G Dependency
2812940_0 yzhao19 61386 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G QOSMaxGRESPerUser
2812939_[3-9%5] yzhao19 61386 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G QOSMaxGRESPerUser
2812940_9 yzhao19 61386 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G Dependency
2812940_8 yzhao19 61386 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G Dependency
2812940_7 yzhao19 61386 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G Dependency
2812940_6 yzhao19 61386 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G Dependency
2812940_5 yzhao19 61386 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G Dependency
2812940_4 yzhao19 61386 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G Dependency
2812940_3 yzhao19 61386 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G Dependency
2812940_2 yzhao19 61386 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G QOSMaxGRESPerUser
2812940_1 yzhao19 61386 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G QOSMaxGRESPerUser
2813516_[0-35%5] yzhao19 60407 gres/gpu:H200:1 QOSMaxGRESPerUser
2813230 mgeldokla 58414 N/A BeginTime
2791403 xzeng4 57995 gres/gpu:A100:4 Resources
2781810 zbsavill 57737 N/A Dependency
2813535 mgeldokla 57701 N/A BeginTime
2811819_[65-100%20] rxu3 53558 N/A JobArrayTaskLimit
2813016 zzhang18 51752 N/A Priority
2813017 zzhang18 51751 gres/gpu:H200:1 Priority
2808524 rsaadatifard 51652 gres/gpu:4 QOSMaxGRESPerUser
2808526 rsaadatifard 51652 gres/gpu:4 QOSMaxGRESPerUser
2808528 rsaadatifard 51652 gres/gpu:4 QOSMaxGRESPerUser
2808530 rsaadatifard 51652 gres/gpu:4 QOSMaxGRESPerUser
2808532 rsaadatifard 51652 gres/gpu:4 QOSMaxGRESPerUser
2808534 rsaadatifard 51652 gres/gpu:4 QOSMaxGRESPerUser
2808536 rsaadatifard 51652 gres/gpu:4 QOSMaxGRESPerUser
2808538 rsaadatifard 51652 gres/gpu:4 QOSMaxGRESPerUser
2808540 rsaadatifard 51652 gres/gpu:4 QOSMaxGRESPerUser
2808542 rsaadatifard 51652 gres/gpu:4 QOSMaxGRESPerUser
2808544 rsaadatifard 51652 gres/gpu:4 QOSMaxGRESPerUser
2808546 rsaadatifard 51652 gres/gpu:4 QOSMaxGRESPerUser
2808548 rsaadatifard 51652 gres/gpu:4 QOSMaxGRESPerUser
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2812835 mttimko 53275 N/A BeginTime
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
     14 N/A compute-2-02
      8 N/A gpu-6-02
      8 N/A gpu-5-41
      8 N/A gpu-5-28
      8 N/A gpu-5-22
      8 N/A gpu-5-21
      7 N/A gpu-5-42
      5 N/A gpu-6-16
      5 N/A gpu-6-04
      5 N/A gpu-6-03
      5 N/A gpu-5-27
      5 N/A gpu-5-24
      5 N/A compute-2-07
      4 gres/gpu:1 gpu-5-11
      4 gres/gpu:1 gpu-4-14
      4 gres/gpu:1 gpu-4-12
      4 gres/gpu:1 gpu-4-11
      4 N/A gpu-6-18
      4 N/A gpu-6-08
      4 N/A gpu-6-01
      4 N/A compute-2-08
      4 N/A compute-2-05
      3 gres/gpu:1,gres/gpu:1 gpu-5-41
      3 gres/gpu:1,gres/gpu:1 gpu-5-28
      3 gres/gpu:1,gres/gpu:1 gpu-5-27
      3 gres/gpu:1,gres/gpu:1 gpu-5-23
      3 gres/gpu:1,gres/gpu:1 gpu-5-21
      3 gres/gpu:1 gpu-5-26
      3 N/A gpu-6-13
      3 N/A compute-4-06
$ sinfo -p short -N -o %N %G %C %T --noheader
aswin-02 (null) 0/64/0/64 reserved
aswin-03 (null) 0/64/0/64 reserved
aswin-04 (null) 0/64/0/64 reserved
aswin-05 (null) 0/64/0/64 reserved
aswin-06 (null) 0/64/0/64 reserved
aswin-07 (null) 0/64/0/64 reserved
aswin-08 (null) 0/64/0/64 reserved
compute-2-01 (null) 64/0/0/64 allocated
compute-2-02 (null) 64/0/0/64 allocated@
compute-2-03 (null) 64/0/0/64 allocated
compute-2-04 (null) 58/6/0/64 mixed@
compute-2-05 (null) 62/2/0/64 mixed-
compute-2-06 (null) 40/24/0/64 mixed@
compute-2-07 (null) 64/0/0/64 allocated
compute-2-08 (null) 61/3/0/64 mixed-
compute-3-01 (null) 142/50/0/192 mixed@
compute-3-02 (null) 187/5/0/192 mixed@
compute-3-03 (null) 182/10/0/192 mixed@
compute-3-04 (null) 12/180/0/192 mixed@
compute-3-05 (null) 132/60/0/192 mixed@
compute-3-06 (null) 132/60/0/192 mixed@
compute-3-07 (null) 131/61/0/192 mixed@
compute-3-08 (null) 132/60/0/192 mixed@
compute-4-01 (null) 66/62/0/128 mixed@
compute-4-02 (null) 124/4/0/128 mixed-
compute-4-03 (null) 128/0/0/128 allocated
compute-4-05 (null) 1/127/0/128 mixed@
compute-4-06 (null) 99/29/0/128 mixed@
compute-4-07 (null) 128/0/0/128 allocated
compute-4-08 (null) 128/0/0/128 allocated
gpu-4-11 gpu:A100:4,gpumem:no_consume:80G 64/0/0/64 allocated
gpu-4-12 gpu:A100:4,gpumem:no_consume:80G 64/0/0/64 allocated
gpu-4-14 gpu:A100:4,gpumem:no_consume:80G 52/12/0/64 mixed-
gpu-4-15 gpu:A100:4,gpumem:no_consume:80G 60/4/0/64 mixed-
gpu-5-11 gpu:H100:4(S:0-1),gpumem:no_consume:80G 80/48/0/128 mixed-
gpu-5-21 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 92/4/0/96 mixed@
gpu-5-22 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 84/12/0/96 mixed-
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 26/70/0/96 mixed-
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 64/32/0/96 mixed@
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 drained
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 16/80/0/96 mixed-
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 92/4/0/96 mixed-
gpu-5-28 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 88/8/0/96 mixed-
gpu-5-31 gpu:H200:8(S:0-1),gpumem:no_consume:141G 96/32/0/128 mixed-
gpu-5-32 gpu:H200:8(S:0-1),gpumem:no_consume:141G 32/96/0/128 mixed-
gpu-5-41 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 92/4/0/96 mixed-
gpu-5-42 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 76/20/0/96 mixed-
gpu-5-43 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 down*
gpu-5-44 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 44/52/0/96 mixed-
gpu-6-01 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 44/52/0/96 mixed-
gpu-6-02 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 80/16/0/96 mixed@
gpu-6-03 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 48/48/0/96 mixed-
gpu-6-04 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 46/50/0/96 mixed@
gpu-6-05 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 44/52/0/96 mixed-
gpu-6-06 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed-
gpu-6-07 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 10/86/0/96 mixed-
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 64/32/0/96 mixed-
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 80/16/0/96 mixed-
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed-
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed-
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed-
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 28/68/0/96 mixed@
gpu-6-14 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed-
gpu-6-15 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 14/82/0/96 mixed-
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 58/38/0/96 mixed-
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 drained
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 36/60/0/96 mixed-
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed-
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 52/44/0/96 mixed-
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 0/0/96/96 down*
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 0/112/0/112 reserved
```

## sacct 2812986,2812987

```
$ sacct -P -j 2812986,2812987 --format=JobID,JobName%30,Partition,State,ExitCode,Submit,Start,End,Elapsed,MaxRSS,ReqMem,AllocTRES%60,NodeList
JobID|JobName|Partition|State|ExitCode|Submit|Start|End|Elapsed|MaxRSS|ReqMem|AllocTRES|NodeList
2812986_0|q_fcd3_forecast_d3_2026122212|short|COMPLETED|0:0|2026-12-22T14:18:19|2026-12-22T14:18:38|2026-12-22T15:07:54|00:49:16||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-32
2812986_0.batch|batch||COMPLETED|0:0|2026-12-22T14:18:38|2026-12-22T14:18:38|2026-12-22T15:07:54|00:49:16|100643308K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-32
2812986_1|q_fcd3_forecast_d3_2026122212|short|COMPLETED|0:0|2026-12-22T14:18:19|2026-12-22T14:22:40|2026-12-22T15:06:54|00:44:14||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2812986_1.batch|batch||COMPLETED|0:0|2026-12-22T14:22:40|2026-12-22T14:22:40|2026-12-22T15:06:54|00:44:14|100643376K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2812986_2|q_fcd3_forecast_d3_2026122212|short|COMPLETED|0:0|2026-12-22T14:18:19|2026-12-22T14:53:31|2026-12-22T15:41:51|00:48:20||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-4-14
2812986_2.batch|batch||COMPLETED|0:0|2026-12-22T14:53:31|2026-12-22T14:53:31|2026-12-22T15:41:51|00:48:20|100660956K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-4-14
2812986_3|q_fcd3_forecast_d3_2026122212|short|COMPLETED|0:0|2026-12-22T14:18:19|2026-12-22T15:03:07|2026-12-22T15:47:37|00:44:30||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2812986_3.batch|batch||COMPLETED|0:0|2026-12-22T15:03:07|2026-12-22T15:03:07|2026-12-22T15:47:37|00:44:30|87414840K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2812986_4|q_fcd3_forecast_d3_2026122212|short|COMPLETED|0:0|2026-12-22T14:18:19|2026-12-22T15:07:09|2026-12-22T15:51:00|00:43:51||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2812986_4.batch|batch||COMPLETED|0:0|2026-12-22T15:07:09|2026-12-22T15:07:09|2026-12-22T15:51:00|00:43:51|93766608K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2812986_5|q_fcd3_forecast_d3_2026122212|short|COMPLETED|0:0|2026-12-22T14:18:19|2026-12-22T15:08:10|2026-12-22T15:57:39|00:49:29||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-32
2812986_5.batch|batch||COMPLETED|0:0|2026-12-22T15:08:10|2026-12-22T15:08:10|2026-12-22T15:57:39|00:49:29|100643428K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-32
2812986_6|q_fcd3_forecast_d3_2026122212|short|COMPLETED|0:0|2026-12-22T14:18:19|2026-12-22T15:09:41|2026-12-22T15:53:41|00:44:00||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2812986_6.batch|batch||COMPLETED|0:0|2026-12-22T15:09:41|2026-12-22T15:09:41|2026-12-22T15:53:41|00:44:00|100642444K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-5-11
2812986_7|q_fcd3_forecast_d3_2026122212|short|COMPLETED|0:0|2026-12-22T14:18:19|2026-12-22T15:15:14|2026-12-22T16:03:18|00:48:04||96G|billing=8,cpu=8,gres/gpu=1,mem=96G,node=1|gpu-4-15
2812986_7.batch|batch||COMPLETED|0:0|2026-12-22T15:15:14|2026-12-22T15:15:14|2026-12-22T16:03:18|00:48:04|98675148K||cpu=8,gres/gpu=1,mem=96G,node=1|gpu-4-15
2812987_0|q_fcd3_forecast_d3_2026122212_post|short|COMPLETED|0:0|2026-12-22T14:18:19|2026-12-22T16:01:19|2026-12-22T16:36:55|00:35:36||160G|billing=8,cpu=8,mem=160G,node=1|compute-2-07
2812987_0.batch|batch||COMPLETED|0:0|2026-12-22T16:01:19|2026-12-22T16:01:19|2026-12-22T16:36:55|00:35:36|58763.50M||cpu=8,mem=160G,node=1|compute-2-07
2812987_1|q_fcd3_forecast_d3_2026122212_post|short|COMPLETED|0:0|2026-12-22T14:18:19|2026-12-22T16:37:14|2026-12-22T17:03:01|00:25:47||160G|billing=8,cpu=8,mem=160G,node=1|compute-2-07
2812987_1.batch|batch||COMPLETED|0:0|2026-12-22T16:37:14|2026-12-22T16:37:14|2026-12-22T17:03:01|00:25:47|54760916K||cpu=8,mem=160G,node=1|compute-2-07
2812987_2|q_fcd3_forecast_d3_2026122212_post|short|COMPLETED|0:0|2026-12-22T14:18:19|2026-12-22T16:58:08|2026-12-22T17:21:17|00:23:09||160G|billing=8,cpu=8,mem=160G,node=1|compute-2-06
2812987_2.batch|batch||COMPLETED|0:0|2026-12-22T16:58:08|2026-12-22T16:58:08|2026-12-22T17:21:17|00:23:09|55078776K||cpu=8,mem=160G,node=1|compute-2-06
2812987_3|q_fcd3_forecast_d3_2026122212_post|short|COMPLETED|0:0|2026-12-22T14:18:19|2026-12-22T16:58:08|2026-12-22T17:20:19|00:22:11||160G|billing=8,cpu=8,mem=160G,node=1|compute-3-01
2812987_3.batch|batch||COMPLETED|0:0|2026-12-22T16:58:08|2026-12-22T16:58:08|2026-12-22T17:20:19|00:22:11|55045848K||cpu=8,mem=160G,node=1|compute-3-01
2812987_4|q_fcd3_forecast_d3_2026122212_post|short|COMPLETED|0:0|2026-12-22T14:18:19|2026-12-22T16:58:08|2026-12-22T17:20:37|00:22:29||160G|billing=8,cpu=8,mem=160G,node=1|compute-3-01
2812987_4.batch|batch||COMPLETED|0:0|2026-12-22T16:58:08|2026-12-22T16:58:08|2026-12-22T17:20:37|00:22:29|55196516K||cpu=8,mem=160G,node=1|compute-3-01
2812987_5|q_fcd3_forecast_d3_2026122212_post|short|COMPLETED|0:0|2026-12-22T14:18:19|2026-12-22T16:58:08|2026-12-22T17:34:12|00:36:04||160G|billing=8,cpu=8,mem=160G,node=1|compute-3-01
2812987_5.batch|batch||COMPLETED|0:0|2026-12-22T16:58:08|2026-12-22T16:58:08|2026-12-22T17:34:12|00:36:04|59695532K||cpu=8,mem=160G,node=1|compute-3-01
2812987_6|q_fcd3_forecast_d3_2026122212_post|short|COMPLETED|0:0|2026-12-22T14:18:19|2026-12-22T16:58:08|2026-12-22T17:20:41|00:22:33||160G|billing=8,cpu=8,mem=160G,node=1|compute-3-01
2812987_6.batch|batch||COMPLETED|0:0|2026-12-22T16:58:08|2026-12-22T16:58:08|2026-12-22T17:20:41|00:22:33|54842688K||cpu=8,mem=160G,node=1|compute-3-01
2812987_7|q_fcd3_forecast_d3_2026122212_post|short|COMPLETED|0:0|2026-12-22T14:18:19|2026-12-22T16:58:08|2026-12-22T17:18:15|00:20:07||160G|billing=8,cpu=8,mem=160G,node=1|compute-4-05
2812987_7.batch|batch||COMPLETED|0:0|2026-12-22T16:58:08|2026-12-22T16:58:08|2026-12-22T17:18:15|00:20:07|55618824K||cpu=8,mem=160G,node=1|compute-4-05
```

## tail $LF_WORK/fcd3_forecast_d3_2026122212/m0/times

```
$ tail -n 200 /home/mgeldokla/scratch/lisflood/fcd3_forecast_d3_2026122212/m0/times
start=2026-12-22T14:18:45Z
member=2026-12-22T12Z
git=e90cb000c4
settings=LF_BASEFLOW_WATER=0 LF_CN_SCALE=0.88 LF_INFIL_MMH=2 LF_LOSS=cn LF_PHASE=1 LF_SPINUP_H=12
solved=2026-12-22T15:07:54Z
post_w9=2026-12-22T16:19:59Z
finish=2026-12-22T16:28:53Z
```

## tail $LF_WORK/fcd3_forecast_d3_2026122212/m0/w9.txt

```
$ tail -n 200 /home/mgeldokla/scratch/lisflood/fcd3_forecast_d3_2026122212/m0/w9.txt
16:01:30 w9 LISFLOOD-FP benchmark: forecast_fcd3_forecast_d3_2026122212_m0 box (128000.0, 856000.0, 206000.0, 946000.0) res 20.0 m, 60 h from 2026-12-22T00:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
16:01:30 built /home/mgeldokla/scratch/lisflood/build_cuda/lisflood (CUDA True) in 0s
16:01:30 LF_STAGE=post: probe result from the solve stage, solver not run
16:01:32 elevation: 30 tiles of 10 m
16:01:37 edges (raw DEM at RES): N: nan 0, z 28.3..553.8, median 286.5, >1 m below inner 786 | S: nan 0, z 26.4..342.4, median 161.1, >1 m below inner 620 | W: nan 0, z 83.5..357.3, median 214.7, >1 m below inner 1149 | E: nan 0, z 27.8..133.5, median 59.9, >1 m below inner 677
16:01:37 row 0 (north edge) every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 177.2 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.9 357.4 330.1 310.6 317.1 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.9 330.2 334.8 335.8 342.9 358.7 3
16:01:37 row 1 every 20th cell: 134.5 133.0 134.4 144.3 140.4 161.1 216.2 223.8 177.6 178.8 179.5 202.3 251.3 268.0 306.9 292.7 261.7 259.5 271.6 283.5 326.2 336.0 342.6 305.7 316.5 313.3 289.9 292.4 348.4 385.3 405.7 339.1 342.4 361.3 362.1 390.1 383.1 367.7 352.9 357.5 327.9 309.8 315.1 340.0 319.7 312.8 332.6 336.3 324.8 353.6 318.8 314.9 333.0 323.2 331.1 335.0 336.4 342.5 356.6 320.0 308.7 31
16:01:37 grid 4500 x 3900 = 17.55 M cells at 20 m; sea 0.0%
16:01:40 NLCD impervious: 30/30 tiles, mean 8.1% paved
16:01:41 channels: 921,400 cells burnt, mean 0.15 m (volume-equivalent)
16:01:42 crossings: 10736 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 3467 notches joined to their outlet (6854 cells)
16:02:24 LF_CHAN_ENFORCE=1: 186,378 of 959,683 channel cells lowered (mean 0.63 m, max 9.97 m, cap 10.0 m), 450 corner steps closed
16:03:00 depressions (4-connected): 380,212 cells carved (mean 0.29 m, max 4.0 m), 1298 basins deeper than the cap kept, 37s
16:03:01 LF_LOSS=cn: AMC II, mean CN 59.4 (HSG A-D + NLCD impervious)
16:04:18 spin-up: 12 observed MRMS hours before the cycle, 0 mm max
16:04:37 HRRR 2026-12-22 12z: forecast hours 1-48 (cycle horizon 48 h), 0 dry drain-down hours; window {'rows': [751, 789], 'cols': [1576, 1611], 'shape': (38, 35), 'neighbourhood': '20,90', 'volume_preserving': False}
16:05:04 LF_PHASE: 0.0% of the precipitation frozen (max 0.0 mm water as snow), min 2 m temperature 3.0 C; 0 of 21 wet hours without a temperature (kept as rain)
16:05:04 rain: max 14 mm, mean 8 mm over 60 h; missing []
16:05:18 effective rain (CN) mean 1 mm of 8 mm (7%)
16:05:18 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 12}
16:05:18 edges (model DEM): N: nan 0, z 26.1..553.8, median 286.4, >1 m below inner 778 | S: nan 0, z 25.1..342.4, median 161.1, >1 m below inner 617 | W: nan 0, z 82.0..357.3, median 214.7, >1 m below inner 1145 | E: nan 0, z 25.6..133.5, median 59.9, >1 m below inner 681
16:05:18 model row 0 every 20th cell: 134.6 133.0 134.4 144.6 141.4 162.6 219.6 229.3 184.6 187.8 176.9 210.8 251.1 267.0 307.2 292.0 263.7 259.5 269.3 283.2 324.7 334.6 339.6 305.6 314.3 313.1 288.3 291.0 349.0 386.2 404.9 338.6 343.1 361.3 362.9 390.2 383.4 368.3 352.1 357.4 330.1 310.6 317.0 340.4 322.0 312.9 331.8 334.1 324.8 351.9 319.5 314.5 334.5 322.6 330.2 334.8 335.8 342.9 358.7 320.7 30
16:05:18 edge flags: sea N/S/W/E 0/0/0/0, chan 192/212/217/367, water 192/424/202/470, rain total row 0 mean 0 mm vs box 1 mm
16:05:22 Manning n: channel/water 0.035, land mean 0.082
16:05:27 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 0.51 -> 0.04 mm (8% kept); solver infiltration off
16:05:46 LF_BASEFLOW_WATER=0: channel start water removed from 326517 lake/reservoir cells
16:05:48 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 216000 | initial_tstep 1 | massint 300 | saveint 300 | fpfric 0.08 | acceleration | cuda | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput
16:05:48 LF_STAGE=post: solver results of the solve stage (2687s)
16:05:48 CUDA: t = 0 snapshot replaced by the start file (the initial state), as the CPU build writes it
16:05:50 flux files scaled by 20 (unit-width q from the CUDA solver -> m3/s)
16:17:07 snapshots: 721 depth and 721 flux snapshots read in 677s (8 worker(s))
16:17:07 peak wet (hmax >= 10 cm, land) 1.6 km2; largest snapshot wet area 0.5 km2; 721 snapshots
16:17:11 fluxes: 721 snapshots; gauge peak flow 
16:19:59 no upload: outputs left in /home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026122212_m0/out
```

## tail $LF_WORK/fcd3_forecast_d3_2026122212/m1/times

```
$ tail -n 200 /home/mgeldokla/scratch/lisflood/fcd3_forecast_d3_2026122212/m1/times
start=2026-12-22T14:22:46Z
member=2026-12-22T06Z
git=e90cb000c4
settings=LF_BASEFLOW_WATER=0 LF_CN_SCALE=0.88 LF_INFIL_MMH=2 LF_LOSS=cn LF_PHASE=1 LF_SPINUP_H=12
solved=2026-12-22T15:06:54Z
post_w9=2026-12-22T16:55:57Z
finish=2026-12-22T17:03:01Z
```
