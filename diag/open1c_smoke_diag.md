# Turing diagnostics: open1c_smoke_diag

2026-12-14T13:11:00Z on compute-2-03.int.turing.wpi.edu, job 2780611, repo cb1f38a738

## disk and quota

```
$ df -h /home/mgeldokla /home/mgeldokla/scratch /home/mgeldokla/scratch/lisflood
Filesystem                                                                                                                                                        Size  Used Avail Use% Mounted on
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/home/1c0b431a-0173-438f-85b5-1dfe3ac805cc     1.8P  1.2P  591T  67% /home
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  591T  67% /scratch
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  591T  67% /scratch
$ readlink -f /home/mgeldokla/scratch
/scratch/mgeldokla
$ quota -s
timeout: failed to run command ‘quota’: Permission denied
$ bash -c du -sh /home/mgeldokla/scratch/lisflood/* 2>/dev/null | sort -h | tail -n 50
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
25G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m3
26G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m2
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
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m0
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m1
41G	/home/mgeldokla/scratch/lisflood/inlets_v1
41G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120600_m0
57G	/home/mgeldokla/scratch/lisflood/statewide_v1
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_any
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_t2
195G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_probe_d3_10m_sep2023
$ du -sh /home/mgeldokla/scratch/lisflood
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m4/results/res-0262.wd': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m4/results/res-0263.wd': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m2/results/res-0343.Qx': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m2/results/res-0344.Qy': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m2/results/res-0342.Qy': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m2/results/res-0343.Qy': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m2/results/res-0342.elev': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m2/results/res-0343.elev': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m2/results/res-0344.wd': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m2/results/res-0342.wd': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m2/results/res-0343.wd': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m2/results/res-0342.Qx': No such file or directory
8.8T	/home/mgeldokla/scratch/lisflood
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
short* up 1-00:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
short* up 1-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
short* up 1-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
short* up 1-00:00:00 30 (null) 64+ 512000+
short* up 1-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
short* up 1-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
short* up 1-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
short* up 1-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
long up 7-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
long up 7-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
long up 7-00:00:00 30 (null) 64+ 512000+
long up 7-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
long up 7-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
long up 7-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
long up 7-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
quick up 12:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
quick up 12:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
quick up 12:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
quick up 12:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
quick up 12:00:00 30 (null) 64+ 512000+
quick up 12:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
quick up 12:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
quick up 12:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
quick up 12:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
research up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
research up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
research up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
research up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
research up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
research up infinite 24 (null) 64+ 512000+
research up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
scavenger up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
scavenger up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
scavenger up infinite 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
scavenger up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
scavenger up infinite 31 (null) 64+ 512000+
scavenger up infinite 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
scavenger up infinite 8 gpu:A30:4(S:0-1),gpumem:no_consume:24G 96 244140
scavenger up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
scavenger up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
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
2780600 q_cb_W1_cref_solve short PENDING 0:00 12:00:00 (Priority) gres/gpu:1
2780595 q_cb_L1_cref_solve short PENDING 0:00 12:00:00 (Priority) gres/gpu:1
2780597 q_cb_L1_curb_solve short PENDING 0:00 12:00:00 (Priority) gres/gpu:1
2780593_[0-7] q_fcd3_forecast_d3_2026121400 short PENDING 0:00 3:00:00 (Priority) gres/gpu:1
2780584_[6-7] q_fcd3_forecast_d3_2026121406 short PENDING 0:00 3:00:00 (Priority) gres/gpu:1
2780594_7 q_fcd3_forecast_d3_2026121400_post short PENDING 0:00 8:00:00 (Dependency) N/A
2780594_6 q_fcd3_forecast_d3_2026121400_post short PENDING 0:00 8:00:00 (Dependency) N/A
2780594_5 q_fcd3_forecast_d3_2026121400_post short PENDING 0:00 8:00:00 (Dependency) N/A
2780594_4 q_fcd3_forecast_d3_2026121400_post short PENDING 0:00 8:00:00 (Dependency) N/A
2780594_3 q_fcd3_forecast_d3_2026121400_post short PENDING 0:00 8:00:00 (Dependency) N/A
2780594_2 q_fcd3_forecast_d3_2026121400_post short PENDING 0:00 8:00:00 (Dependency) N/A
2780594_1 q_fcd3_forecast_d3_2026121400_post short PENDING 0:00 8:00:00 (Dependency) N/A
2780609 q_cb_M1_readout short PENDING 0:00 1:00:00 (Dependency) N/A
2780608 q_cb_M1_curb_post short PENDING 0:00 8:00:00 (Dependency) N/A
2780607 q_cb_M1_curb_solve short PENDING 0:00 12:00:00 (Priority) gres/gpu:1
2780606 q_cb_M1_cref_post short PENDING 0:00 8:00:00 (Dependency) N/A
2780605 q_cb_M1_cref_solve short PENDING 0:00 12:00:00 (Priority) gres/gpu:1
2780604 q_cb_W1_readout short PENDING 0:00 1:00:00 (Dependency) N/A
2780603 q_cb_W1_curb_post short PENDING 0:00 8:00:00 (Dependency) N/A
2780602 q_cb_W1_curb_solve short PENDING 0:00 12:00:00 (Priority) gres/gpu:1
2780601 q_cb_W1_cref_post short PENDING 0:00 8:00:00 (Dependency) N/A
2780599 q_cb_L1_readout short PENDING 0:00 1:00:00 (Dependency) N/A
2780598 q_cb_L1_curb_post short PENDING 0:00 8:00:00 (Dependency) N/A
2780596 q_cb_L1_cref_post short PENDING 0:00 8:00:00 (Dependency) N/A
2780594_0 q_fcd3_forecast_d3_2026121400_post short PENDING 0:00 8:00:00 (Dependency) N/A
2780585_7 q_fcd3_forecast_d3_2026121406_post short PENDING 0:00 8:00:00 (Dependency) N/A
2780585_6 q_fcd3_forecast_d3_2026121406_post short PENDING 0:00 8:00:00 (Dependency) N/A
2780585_5 q_fcd3_forecast_d3_2026121406_post short PENDING 0:00 8:00:00 (Dependency) N/A
2780585_4 q_fcd3_forecast_d3_2026121406_post short PENDING 0:00 8:00:00 (Dependency) N/A
2780585_3 q_fcd3_forecast_d3_2026121406_post short PENDING 0:00 8:00:00 (Dependency) N/A
2780585_2 q_fcd3_forecast_d3_2026121406_post short PENDING 0:00 8:00:00 (Dependency) N/A
2780655 flood_queue short PENDING 0:00 20:00 (BeginTime) N/A
2780584_5 q_fcd3_forecast_d3_2026121406 short RUNNING 2:47 3:00:00 gpu-5-32 gres/gpu:1
2780611 q_open1c_smoke_diag short RUNNING 2:17 30:00 compute-2-03 N/A
2780585_1 q_fcd3_forecast_d3_2026121406_post short RUNNING 17:50 8:00:00 compute-2-02 N/A
2780584_4 q_fcd3_forecast_d3_2026121406 short RUNNING 17:50 3:00:00 gpu-5-32 gres/gpu:1
2780585_0 q_fcd3_forecast_d3_2026121406_post short RUNNING 21:51 8:00:00 compute-2-01 N/A
2780584_2 q_fcd3_forecast_d3_2026121406 short RUNNING 21:51 3:00:00 gpu-5-11 gres/gpu:1
2780584_3 q_fcd3_forecast_d3_2026121406 short RUNNING 21:51 3:00:00 gpu-5-32 gres/gpu:1
array tasks expanded: 47, job records: 39
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2780584 short     mgeldokl      61600          0        279      60316          6       1000
        2780585 short     mgeldokl      61600          0        279      60316          6       1000
        2780588 short     mgeldokl      61600          0        279      60316          6       1000
        2780589 short     mgeldokl      61600          0        279      60316          6       1000
        2780590 short     mgeldokl      61600          0        279      60316          6       1000
        2780591 short     mgeldokl      61600          0        279      60316          6       1000
        2780592 short     mgeldokl      61600          0        279      60316          6       1000
        2780593 short     mgeldokl      61600          0        279      60316          6       1000
        2780594 short     mgeldokl      61600          0        279      60316          6       1000
        2780595 short     mgeldokl      61600          0        279      60316          6       1000
        2780596 short     mgeldokl      61600          0        279      60316          6       1000
        2780597 short     mgeldokl      61600          0        279      60316          6       1000
        2780598 short     mgeldokl      61600          0        279      60316          6       1000
        2780599 short     mgeldokl      61600          0        279      60316          5       1000
        2780600 short     mgeldokl      61600          0        279      60316          6       1000
        2780601 short     mgeldokl      61600          0        279      60316          6       1000
        2780602 short     mgeldokl      61600          0        279      60316          6       1000
        2780603 short     mgeldokl      61600          0        279      60316          6       1000
        2780604 short     mgeldokl      61600          0        279      60316          5       1000
        2780605 short     mgeldokl      61600          0        279      60316          6       1000
        2780606 short     mgeldokl      61600          0        279      60316          6       1000
        2780607 short     mgeldokl      61600          0        279      60316          6       1000
        2780608 short     mgeldokl      61600          0        279      60316          6       1000
        2780609 short     mgeldokl      61600          0        279      60316          5       1000
        2780612 short     mgeldokl      61600          0        279      60316          6       1000
        2780613 short     mgeldokl      61600          0        279      60316          6       1000
        2780614 short     mgeldokl      61600          0        279      60316          6       1000
        2780615 short     mgeldokl      61600          0        279      60316          6       1000
        2780616 short     mgeldokl      61600          0        279      60316          6       1000
        2780617 short     mgeldokl      61600          0        279      60316          6       1000
        2780618 short     mgeldokl      61600          0        279      60316          6       1000
        2780655 short     mgeldokl      61452          0        132      60316          5       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G down*
      3 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G allocated
      1 gpu-4-14 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G down*
      7 aswin-02 EPYC-7543 (null) reserved
      3 compute-2-01 EPYC-7543,AMD (null) allocated
      5 compute-2-03 EPYC-7543,AMD (null) mixed
      2 compute-3-04 EPYC-9654,AMD (null) allocated
      1 compute-3-02 EPYC-9654,AMD (null) idle
      5 compute-3-01 EPYC-9654,AMD (null) mixed
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G mixed-
      2 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G mixed-
      1 compute-4-05 Intel,6767P (null) allocated
      1 compute-4-03 Intel,6767P (null) idle
      5 compute-4-01 Intel,6767P (null) mixed
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G reserved
      1 gpu-5-24 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G down*
     11 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed
      1 gpu-6-17 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G drained
     19 gpu-6-01 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed
      1 gpu-3-01 V100 gpu:V100:10(S:0-1),gpumem:no_consume:32G drained
      1 $ sinfo -N -p short -o %N %f %G %T --noheader
$ squeue -p short -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2413510 ttjokro 174052 N/A DependencyNeverSatisfied
2589697 zhuang5 158928 N/A Dependency
2210407 zhuang5 158928 N/A DependencyNeverSatisfied
2210346 zhuang5 158928 N/A DependencyNeverSatisfied
2422034 bluitel 144120 N/A DependencyNeverSatisfied
2684774 vajagadeesh 133031 N/A DependencyNeverSatisfied
2691966 vajagadeesh 126464 N/A DependencyNeverSatisfied
2692331 vajagadeesh 126223 N/A DependencyNeverSatisfied
2694798 vajagadeesh 124555 N/A DependencyNeverSatisfied
2426714 aakarande 107227 N/A DependencyNeverSatisfied
2426715 aakarande 107225 N/A Dependency
2426647 aakarande 107225 N/A DependencyNeverSatisfied
2618870 oiguest 98346 gres/gpu:1 Dependency
2618869 oiguest 98346 gres/gpu:1 Dependency
2618868 oiguest 98346 gres/gpu:1 Dependency
2618867 oiguest 98346 gres/gpu:1 Dependency
2618866 oiguest 98346 gres/gpu:1 DependencyNeverSatisfied
2725681_[0-19] adfield 95413 gres/gpu:A100:1 DependencyNeverSatisfied
2725682 adfield 95413 N/A DependencyNeverSatisfied
2735815_5 egsmith 77303 gres/gpu:1 Dependency
2735815_4 egsmith 77303 gres/gpu:1 Dependency
2735815_3 egsmith 77303 gres/gpu:1 Dependency
2735815_2 egsmith 77303 gres/gpu:1 Dependency
2735815_1 egsmith 77303 gres/gpu:1 Dependency
2735815_0 egsmith 77303 gres/gpu:1 Dependency
2735814_[0-5%2] egsmith 77303 gres/gpu:1 Dependency
2778062_[17-21%8] mttimko 65088 N/A JobArrayTaskLimit
2774268_[0-5%6] egsmith 63356 gres/gpu:1 Dependency
2774269_[0-5%6] egsmith 63355 gres/gpu:1 Dependency
2780421 yzhao19 62288 gres/gpu:A100:1,gres/gpumem:75G Priority
2780422_[0-5%3] yzhao19 62288 gres/gpu:A100:1,gres/gpumem:75G Dependency
2780518 yzhao19 61609 N/A Dependency
2780600 mgeldokla 61600 gres/gpu:1 Priority
2780595 mgeldokla 61600 gres/gpu:1 Priority
2780597 mgeldokla 61600 gres/gpu:1 Priority
2780593_[0-7] mgeldokla 61600 gres/gpu:1 Priority
2780584_[6-7] mgeldokla 61600 gres/gpu:1 Priority
2780594_7 mgeldokla 61600 N/A Dependency
2780594_6 mgeldokla 61600 N/A Dependency
2780594_5 mgeldokla 61600 N/A Dependency
2780594_4 mgeldokla 61600 N/A Dependency
2780594_3 mgeldokla 61600 N/A Dependency
2780594_2 mgeldokla 61600 N/A Dependency
2780594_1 mgeldokla 61600 N/A Dependency
2780609 mgeldokla 61600 N/A Dependency
2780608 mgeldokla 61600 N/A Dependency
2780607 mgeldokla 61600 gres/gpu:1 Priority
2780606 mgeldokla 61600 N/A Dependency
2780605 mgeldokla 61600 gres/gpu:1 Priority
2780604 mgeldokla 61600 N/A Dependency
2780603 mgeldokla 61600 N/A Dependency
2780602 mgeldokla 61600 gres/gpu:1 Priority
2780601 mgeldokla 61600 N/A Dependency
2780599 mgeldokla 61600 N/A Dependency
2780598 mgeldokla 61600 N/A Dependency
2780596 mgeldokla 61600 N/A Dependency
2780594_0 mgeldokla 61600 N/A Dependency
2780585_7 mgeldokla 61600 N/A Dependency
2780585_6 mgeldokla 61600 N/A Dependency
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2768836 mttimko 84636 N/A Dependency
2755315 egsmith 79370 gres/gpu:V100:1 ReqNodeNotAvail, UnavailableNodes:gpu-4-14,gpu-5-24,whitehill-0-02
2780680 mttimko 62964 N/A BeginTime
2734654 qli7 45577 gres/gpu:H200:1 Nodes required for job are DOWN, DRAINED or reserved for jobs in higher priority partitions
2780307 dsingh1 15688 gres/gpu:1,gres/gpumem:24G Dependency
2780308 dsingh1 15664 gres/gpu:1,gres/gpumem:24G QOSMaxGRESPerUser
2780668 dsingh1 14002 gres/gpu:1,gres/gpumem:24G QOSMaxGRESPerUser
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
     15 N/A gpu-5-21
      8 N/A gpu-5-42
      8 N/A compute-3-07
      8 N/A compute-3-06
      8 N/A compute-3-04
      8 N/A compute-2-03
      7 N/A compute-2-08
      7 N/A compute-2-01
      6 N/A gpu-5-44
      6 N/A compute-3-08
      6 N/A compute-2-04
      5 N/A compute-2-07
      5 N/A compute-2-02
      4 gres/gpu:1 gpu-5-44
      4 N/A gpu-5-41
      4 N/A compute-3-01
      3 gres/gpu:1 gpu-5-42
      3 gres/gpu:1 gpu-5-32
      3 N/A compute-3-03
      3 N/A compute-2-05
      2 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G gpu-6-09
      2 gres/gpu:A100:1 gpu-4-15
      2 gres/gpu:A100:1 gpu-4-12
      2 gres/gpu:A100:1 gpu-4-11
      2 gres/gpu:4 gpu-5-31
      2 gres/gpu:1,gres/gpumem:80G gpu-5-11
      2 gres/gpu:1,gres/gpumem:40G gpu-5-43
      2 gres/gpu:1,gres/gpumem:40G gpu-5-26
      2 gres/gpu:1 gpu-6-12
      2 gres/gpu:1 gpu-6-06
$ sinfo -p short -N -o %N %G %C %T --noheader
aswin-02 (null) 0/64/0/64 reserved
aswin-03 (null) 0/64/0/64 reserved
aswin-04 (null) 0/64/0/64 reserved
aswin-05 (null) 0/64/0/64 reserved
aswin-06 (null) 0/64/0/64 reserved
aswin-07 (null) 0/64/0/64 reserved
aswin-08 (null) 0/64/0/64 reserved
compute-2-01 (null) 64/0/0/64 allocated
compute-2-02 (null) 64/0/0/64 allocated
compute-2-03 (null) 61/3/0/64 mixed
compute-2-04 (null) 56/8/0/64 mixed
compute-2-05 (null) 64/0/0/64 allocated
compute-2-06 (null) 40/24/0/64 mixed
compute-2-07 (null) 48/16/0/64 mixed
compute-2-08 (null) 61/3/0/64 mixed
compute-3-01 (null) 161/31/0/192 mixed
compute-3-02 (null) 0/192/0/192 idle
compute-3-03 (null) 116/76/0/192 mixed
compute-3-04 (null) 192/0/0/192 allocated
compute-3-05 (null) 88/104/0/192 mixed
compute-3-06 (null) 176/16/0/192 mixed
compute-3-07 (null) 192/0/0/192 allocated
compute-3-08 (null) 182/10/0/192 mixed
compute-4-01 (null) 112/16/0/128 mixed
compute-4-02 (null) 64/64/0/128 mixed
compute-4-03 (null) 0/128/0/128 idle
compute-4-05 (null) 128/0/0/128 allocated
compute-4-06 (null) 112/16/0/128 mixed
compute-4-07 (null) 108/20/0/128 mixed
compute-4-08 (null) 17/111/0/128 mixed
gpu-3-01 gpu:V100:10(S:0-1),gpumem:no_consume:32G 0/0/80/80 drained
gpu-4-11 gpu:A100:4,gpumem:no_consume:80G 64/0/0/64 allocated
gpu-4-12 gpu:A100:4,gpumem:no_consume:80G 64/0/0/64 allocated
gpu-4-14 gpu:A100:4,gpumem:no_consume:80G 0/0/64/64 down*
gpu-4-15 gpu:A100:4,gpumem:no_consume:80G 64/0/0/64 allocated
gpu-5-11 gpu:H100:4(S:0-1),gpumem:no_consume:80G 24/104/0/128 mixed-
gpu-5-21 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 66/30/0/96 mixed
gpu-5-22 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 14/82/0/96 mixed
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 10/86/0/96 mixed
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 down*
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 32/64/0/96 mixed
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 36/60/0/96 mixed
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 32/64/0/96 mixed
gpu-5-28 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 2/94/0/96 mixed
gpu-5-31 gpu:H200:8(S:0-1),gpumem:no_consume:141G 32/96/0/128 mixed-
gpu-5-32 gpu:H200:8(S:0-1),gpumem:no_consume:141G 48/80/0/128 mixed-
gpu-5-41 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 54/42/0/96 mixed
gpu-5-42 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 76/20/0/96 mixed
gpu-5-43 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 28/68/0/96 mixed
gpu-5-44 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 74/22/0/96 mixed
gpu-6-01 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-02 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-03 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed
gpu-6-04 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed
gpu-6-05 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 32/64/0/96 mixed
gpu-6-06 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-07 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 2/94/0/96 mixed
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 10/86/0/96 mixed
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 2/94/0/96 mixed
gpu-6-14 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 2/94/0/96 mixed
gpu-6-15 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 2/94/0/96 mixed
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 drained
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 6/90/0/96 mixed
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 4/92/0/96 mixed
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 0/96/0/96 reserved
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 0/0/112/112 down*
```

## tail $LF_WORK/open_base_v1/open1_ev20150531_base/w9_tail.txt

```
$ tail -n 80 /home/mgeldokla/scratch/lisflood/open_base_v1/open1_ev20150531_base/w9_tail.txt
12:19:16 model row 0 every 20th cell: 157.3 156.9 127.1 113.0 114.5 92.8 112.0 88.5 93.5 79.4 78.8 69.8 77.0 80.5 99.8 85.0 80.1 78.1 77.1 92.7 101.5 99.5 79.6 60.4 59.7 60.7 63.0 61.4 59.7 59.6 73.6 75.7 46.8 59.6 44.6 43.6 57.0 56.8 56.4 40.1 38.9 38.8 38.0 37.6 44.5 45.5 42.2 38.6 41.7 41.3
12:19:16 edge flags: sea N/S/W/E 0/0/0/0, chan 60/77/44/51, water 104/47/47/79, rain total row 0 mean 4 mm vs box 7 mm
12:19:17 Manning n: channel/water 0.035, land mean 0.086
12:19:17 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 7.23 -> 2.36 mm (33% kept); solver infiltration off
12:19:18 par: DEMfile dem.asc | resroot res | dirroot results | sim_time 118800 | initial_tstep 1 | massint 300 | saveint 1800 | fpfric 0.08 | acceleration | manningfile n.asc | dynamicrainfile rain.nc | bcifile run.bci | startfile start.wd | qoutput | hazard
13:08:09 LISFLOOD-FP run 2931s
13:08:09 n 8.1.0 (double)
CUDA supported
Rectangular channels only.
_CALCULATE_Q_MODE 1.
***************************

Loading parameters... 'run.par'
DEMfile = dem.asc
resroot = res
dirroot = results
sim_time = 118800.000
initial_tstep = 1.000
massint = 300.000
saveint = 1800.000
fpfric = 0.080
acceleration

Using acceleration formulation for floodplain flow
manningfile = n.asc
dynamicrainfile = rain.nc
bcifile = run.bci
startfile = start.wd
qoutput
hazard

Hazard mode on
Reading parameters done.

Reading command line.
Reading command line done.


Start Date: 14/12/2026 
Start Time: 12:19:18 

Loading DEM1000x1000
BL corner	(192000.000000,892000.000000)
NODATA_value	-9999.000000
Done.

Loading startfile Done.

Loading boundary condition IDs
FREE on N side start 192000.000000 end 212000.000000
FREE on S side start 192000.000000 end 212000.000000
FREE on W side start 892000.000000 end 912000.000000
FREE on E side start 892000.000000 end 912000.000000
Done.

No bdyfile used
Done.

Loading floodplain Manning's n dataDone.

Porosity off

Starting time steps: acceleration mode

loop time 2929.000000
Finished.


Finish Date: 14/12/2026 
Finish Time: 13:8:9 


  Total computation time: 48.85 mins


13:08:30 snapshots: 67 depth and 67 flux snapshots read in 22s (1 worker(s))
13:08:30 peak wet (hmax >= 10 cm, land) 1.6 km2; largest snapshot wet area 0.5 km2; 67 snapshots
13:08:31 fluxes: 67 snapshots; gauge peak flow 
13:08:51 velocity ({'snapshots': 67, 'vmax_source': 'maxVc (every time step)', 'dv_source': 'max(snapshot h x speed, maxVc x maxVcd)'}): peak speed on wet land p50/p95/max 0.52/2.16/9.34 m/s, peak dv max 5.89 m2/s, 20s
13:08:53 no upload: outputs left in /home/mgeldokla/scratch/lisflood/open_base_v1/work_open1_ev20150531_base/run_ev20150531_proto_open1_ev20150531_base/out
```

## tail $LF_WORK/open_base_v1/open1_ev20150531_base/score_v2.json

```
$ tail -n 80 /home/mgeldokla/scratch/lisflood/open_base_v1/open1_ev20150531_base/score_v2.json
0.0,
0.0,
1.0,
1.0
],
"_chance": [
0.04988,
0.18518,
0.09729,
0.09729
]
},
"0.1": {
"k": 249,
"share": 0.1001609010458568,
"site_recall": 0.5,
"site_hits": 2.0,
"chance_recall": 0.20633949443925437,
"label_hits": 2.0,
"label_recall": 0.5,
"lift": 2.423190971552944,
"seg_recall": 0.3333333333333333,
"csi": {
"site": [
2,
2,
89
],
"seg": [
3,
6,
246
],
"csi_site": 0.021505376344086023,
"csi_seg": 0.011764705882352941
},
"fss": {
"100": {
"fss": 0.020131939494248963,
"num": 150134.3125,
"den": 153218.90625,
"chance": 0.019718616273234735
},
"300": {
"fss": 0.026177378180164523,
"num": 104259.9453125,
"den": 107062.5625,
"chance": 0.06943498106374374
},
"1000": {
"fss": 0.03926960773203536,
"num": 65569.984375,
"den": 68250.140625,
"chance": 0.12955618707419714
}
},
"_hits": [
0.0,
0.0,
1.0,
1.0
],
"_chance": [
0.10016,
0.34455,
0.19033,
0.19033
]
}
},
"pr_auc": {
"seg": 0.1166110465520495,
"seg_chance": 0.0036202735317779565,
"site": 0.08881235709146522,
"site_chance": 0.0016122531237404273
}
}
},
"primary": true
}
```
