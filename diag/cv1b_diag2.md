# Turing diagnostics: cv1b_diag2

2026-12-14T13:16:30Z on compute-2-03.int.turing.wpi.edu, job 2780684, repo 162ba014c8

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
28G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m4
28G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_fg_L1_0p5m
29G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_dm_sep2023_a_m1100z
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_18z_nb10p90
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_18z_nb20p75
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_18z_raw
30G	/home/mgeldokla/scratch/lisflood/run_forecast_hindcast_d3_sep2023_18z
31G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m3
32G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m2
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
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m1
41G	/home/mgeldokla/scratch/lisflood/inlets_v1
41G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120600_m0
41G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m0
57G	/home/mgeldokla/scratch/lisflood/statewide_v1
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_any
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_t2
195G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_probe_d3_10m_sep2023
$ du -sh /home/mgeldokla/scratch/lisflood
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m5/results/res-0072.elev': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m5/results/res-0071.elev.gz.tmp': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m5/results/res-0071.elev': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m5/results/res-0072.elev.gz.tmp': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m5/results/res-0070.elev': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m4/results/res-0348.wd': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m4/results/res-0348.Qy': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m4/results/res-0350.Qx': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m2/results/res-0431.Qy': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m2/results/res-0429.Qy': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m2/results/res-0431.Qx': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m2/results/res-0431.elev': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m2/results/res-0430.wd': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m2/results/res-0429.wd': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m2/results/res-0431.wd': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m2/results/res-0430.Qy': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m2/results/res-0430.Qx': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121406_m2/results/res-0429.elev': No such file or directory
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
2780685_[13-27%12] q_ga1b_runs long PENDING 0:00 8:00:00 (JobArrayTaskLimit) N/A
2780685_12 q_ga1b_runs long RUNNING 0:03 8:00:00 compute-3-05 N/A
2780685_0 q_ga1b_runs long RUNNING 1:33 8:00:00 compute-2-07 N/A
2780685_1 q_ga1b_runs long RUNNING 1:33 8:00:00 compute-2-06 N/A
2780685_2 q_ga1b_runs long RUNNING 1:33 8:00:00 compute-4-08 N/A
2780685_3 q_ga1b_runs long RUNNING 1:33 8:00:00 compute-4-08 N/A
2780685_4 q_ga1b_runs long RUNNING 1:33 8:00:00 compute-4-08 N/A
2780685_6 q_ga1b_runs long RUNNING 1:33 8:00:00 compute-4-08 N/A
2780685_7 q_ga1b_runs long RUNNING 1:33 8:00:00 compute-3-06 N/A
2780685_8 q_ga1b_runs long RUNNING 1:33 8:00:00 compute-3-05 N/A
2780685_9 q_ga1b_runs long RUNNING 1:33 8:00:00 compute-3-05 N/A
2780685_10 q_ga1b_runs long RUNNING 1:33 8:00:00 compute-3-05 N/A
2780685_11 q_ga1b_runs long RUNNING 1:33 8:00:00 compute-3-05 N/A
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
2780683 flood_queue short PENDING 0:00 20:00 (BeginTime) N/A
2780687 q_ga1b_diag1 short PENDING 0:00 30:00 (Dependency) N/A
2780686 q_ga1b_collect short PENDING 0:00 1:00:00 (Dependency) N/A
2780584_5 q_fcd3_forecast_d3_2026121406 short RUNNING 7:35 3:00:00 gpu-5-32 gres/gpu:1
2780585_1 q_fcd3_forecast_d3_2026121406_post short RUNNING 22:38 8:00:00 compute-2-02 N/A
2780584_4 q_fcd3_forecast_d3_2026121406 short RUNNING 22:38 3:00:00 gpu-5-32 gres/gpu:1
2780585_0 q_fcd3_forecast_d3_2026121406_post short RUNNING 26:39 8:00:00 compute-2-01 N/A
2780584_2 q_fcd3_forecast_d3_2026121406 short RUNNING 26:39 3:00:00 gpu-5-11 gres/gpu:1
2780584_3 q_fcd3_forecast_d3_2026121406 short RUNNING 26:39 3:00:00 gpu-5-32 gres/gpu:1
2780684 q_cv1b_diag2 short RUNNING 1:34 30:00 compute-2-03 N/A
array tasks expanded: 76, job records: 54
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2780584 short     mgeldokl      61625          0        304      60316          6       1000
        2780585 short     mgeldokl      61625          0        304      60316          6       1000
        2780588 short     mgeldokl      61625          0        304      60316          6       1000
        2780589 short     mgeldokl      61625          0        304      60316          6       1000
        2780590 short     mgeldokl      61625          0        304      60316          6       1000
        2780591 short     mgeldokl      61625          0        304      60316          6       1000
        2780592 short     mgeldokl      61625          0        304      60316          6       1000
        2780593 short     mgeldokl      61625          0        304      60316          6       1000
        2780594 short     mgeldokl      61625          0        304      60316          6       1000
        2780595 short     mgeldokl      61625          0        304      60316          6       1000
        2780596 short     mgeldokl      61625          0        304      60316          6       1000
        2780597 short     mgeldokl      61625          0        304      60316          6       1000
        2780598 short     mgeldokl      61625          0        304      60316          6       1000
        2780599 short     mgeldokl      61625          0        304      60316          5       1000
        2780600 short     mgeldokl      61625          0        304      60316          6       1000
        2780601 short     mgeldokl      61625          0        304      60316          6       1000
        2780602 short     mgeldokl      61625          0        304      60316          6       1000
        2780603 short     mgeldokl      61625          0        304      60316          6       1000
        2780604 short     mgeldokl      61625          0        304      60316          5       1000
        2780605 short     mgeldokl      61625          0        304      60316          6       1000
        2780606 short     mgeldokl      61625          0        304      60316          6       1000
        2780607 short     mgeldokl      61625          0        304      60316          6       1000
        2780608 short     mgeldokl      61625          0        304      60316          6       1000
        2780609 short     mgeldokl      61625          0        304      60316          5       1000
        2780612 short     mgeldokl      61625          0        304      60316          6       1000
        2780613 short     mgeldokl      61625          0        304      60316          6       1000
        2780614 short     mgeldokl      61625          0        304      60316          6       1000
        2780615 short     mgeldokl      61625          0        304      60316          6       1000
        2780616 short     mgeldokl      61625          0        304      60316          6       1000
        2780617 short     mgeldokl      61625          0        304      60316          6       1000
        2780618 short     mgeldokl      61625          0        304      60316          6       1000
        2780683 short     mgeldokl      61328          0          7      60316          5       1000
        2780685 long      mgeldokl      60428          0          7      60316          6        100
        2780686 short     mgeldokl      61327          0          7      60316          5       1000
        2780687 short     mgeldokl      61327          0          7      60316          5       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G down*
      3 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G allocated
      1 gpu-4-14 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G down*
      7 aswin-02 EPYC-7543 (null) reserved
      4 compute-2-01 EPYC-7543,AMD (null) allocated
      4 compute-2-03 EPYC-7543,AMD (null) mixed
      3 compute-3-04 EPYC-9654,AMD (null) allocated
      1 compute-3-02 EPYC-9654,AMD (null) idle
      4 compute-3-01 EPYC-9654,AMD (null) mixed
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
2684774 vajagadeesh 133056 N/A DependencyNeverSatisfied
2691966 vajagadeesh 126489 N/A DependencyNeverSatisfied
2692331 vajagadeesh 126248 N/A DependencyNeverSatisfied
2694798 vajagadeesh 124580 N/A DependencyNeverSatisfied
2426714 aakarande 107227 N/A DependencyNeverSatisfied
2426715 aakarande 107225 N/A Dependency
2426647 aakarande 107225 N/A DependencyNeverSatisfied
2618870 oiguest 98371 gres/gpu:1 Dependency
2618869 oiguest 98371 gres/gpu:1 Dependency
2618868 oiguest 98371 gres/gpu:1 Dependency
2618867 oiguest 98371 gres/gpu:1 Dependency
2618866 oiguest 98371 gres/gpu:1 DependencyNeverSatisfied
2725681_[0-19] adfield 95438 gres/gpu:A100:1 DependencyNeverSatisfied
2725682 adfield 95438 N/A DependencyNeverSatisfied
2735815_5 egsmith 77328 gres/gpu:1 Dependency
2735815_4 egsmith 77328 gres/gpu:1 Dependency
2735815_3 egsmith 77328 gres/gpu:1 Dependency
2735815_2 egsmith 77328 gres/gpu:1 Dependency
2735815_1 egsmith 77328 gres/gpu:1 Dependency
2735815_0 egsmith 77328 gres/gpu:1 Dependency
2735814_[0-5%2] egsmith 77328 gres/gpu:1 Dependency
2778062_[17-21%8] mttimko 65113 N/A JobArrayTaskLimit
2774268_[0-5%6] egsmith 63381 gres/gpu:1 Dependency
2774269_[0-5%6] egsmith 63380 gres/gpu:1 Dependency
2780421 yzhao19 62313 gres/gpu:A100:1,gres/gpumem:75G Priority
2780422_[0-5%3] yzhao19 62313 gres/gpu:A100:1,gres/gpumem:75G Dependency
2780518 yzhao19 61634 N/A Dependency
2780600 mgeldokla 61625 gres/gpu:1 Priority
2780595 mgeldokla 61625 gres/gpu:1 Priority
2780597 mgeldokla 61625 gres/gpu:1 Priority
2780593_[0-7] mgeldokla 61625 gres/gpu:1 Priority
2780584_[6-7] mgeldokla 61625 gres/gpu:1 Priority
2780594_7 mgeldokla 61625 N/A Dependency
2780594_6 mgeldokla 61625 N/A Dependency
2780594_5 mgeldokla 61625 N/A Dependency
2780594_4 mgeldokla 61625 N/A Dependency
2780594_3 mgeldokla 61625 N/A Dependency
2780594_2 mgeldokla 61625 N/A Dependency
2780594_1 mgeldokla 61625 N/A Dependency
2780609 mgeldokla 61625 N/A Dependency
2780608 mgeldokla 61625 N/A Dependency
2780607 mgeldokla 61625 gres/gpu:1 Priority
2780606 mgeldokla 61625 N/A Dependency
2780605 mgeldokla 61625 gres/gpu:1 Priority
2780604 mgeldokla 61625 N/A Dependency
2780603 mgeldokla 61625 N/A Dependency
2780602 mgeldokla 61625 gres/gpu:1 Priority
2780601 mgeldokla 61625 N/A Dependency
2780599 mgeldokla 61625 N/A Dependency
2780598 mgeldokla 61625 N/A Dependency
2780596 mgeldokla 61625 N/A Dependency
2780594_0 mgeldokla 61625 N/A Dependency
2780585_7 mgeldokla 61625 N/A Dependency
2780585_6 mgeldokla 61625 N/A Dependency
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2768836 mttimko 84661 N/A Dependency
2755315 egsmith 79395 gres/gpu:V100:1 ReqNodeNotAvail, UnavailableNodes:gpu-4-14,gpu-5-24,whitehill-0-02
2780680 mttimko 62989 N/A BeginTime
2734654 qli7 45602 gres/gpu:H200:1 Nodes required for job are DOWN, DRAINED or reserved for jobs in higher priority partitions
2780307 dsingh1 15713 gres/gpu:1,gres/gpumem:24G Dependency
2780308 dsingh1 15689 gres/gpu:1,gres/gpumem:24G QOSMaxGRESPerUser
2780668 dsingh1 14027 gres/gpu:1,gres/gpumem:24G QOSMaxGRESPerUser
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
compute-2-06 (null) 56/8/0/64 mixed
compute-2-07 (null) 64/0/0/64 allocated
compute-2-08 (null) 61/3/0/64 mixed
compute-3-01 (null) 161/31/0/192 mixed
compute-3-02 (null) 0/192/0/192 idle
compute-3-03 (null) 116/76/0/192 mixed
compute-3-04 (null) 192/0/0/192 allocated
compute-3-05 (null) 168/24/0/192 mixed
compute-3-06 (null) 192/0/0/192 allocated
compute-3-07 (null) 192/0/0/192 allocated
compute-3-08 (null) 182/10/0/192 mixed
compute-4-01 (null) 112/16/0/128 mixed
compute-4-02 (null) 64/64/0/128 mixed
compute-4-03 (null) 0/128/0/128 idle
compute-4-05 (null) 128/0/0/128 allocated
compute-4-06 (null) 112/16/0/128 mixed
compute-4-07 (null) 108/20/0/128 mixed
compute-4-08 (null) 81/47/0/128 mixed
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

## sacct 2779104

```
$ sacct -P -j 2779104 --format=JobID,JobName%30,Partition,State,ExitCode,Submit,Start,End,Elapsed,MaxRSS,ReqMem,AllocTRES%60,NodeList
JobID|JobName|Partition|State|ExitCode|Submit|Start|End|Elapsed|MaxRSS|ReqMem|AllocTRES|NodeList
2779104_0|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:00:32|2026-12-13T12:41:23|00:40:51||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-04
2779104_0.batch|batch||COMPLETED|0:0|2026-12-13T12:00:32|2026-12-13T12:00:32|2026-12-13T12:41:23|00:40:51|4581760K||cpu=16,mem=64G,node=1|compute-2-04
2779104_1|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:00:32|2026-12-13T12:13:17|00:12:45||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-01
2779104_1.batch|batch||COMPLETED|0:0|2026-12-13T12:00:32|2026-12-13T12:00:32|2026-12-13T12:13:17|00:12:45|2765568K||cpu=16,mem=64G,node=1|compute-4-01
2779104_2|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:00:32|2026-12-13T12:14:40|00:14:08||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-01
2779104_2.batch|batch||COMPLETED|0:0|2026-12-13T12:00:32|2026-12-13T12:00:32|2026-12-13T12:14:40|00:14:08|2587784K||cpu=16,mem=64G,node=1|compute-4-01
2779104_3|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:00:32|2026-12-13T12:13:59|00:13:27||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-08
2779104_3.batch|batch||COMPLETED|0:0|2026-12-13T12:00:32|2026-12-13T12:00:32|2026-12-13T12:13:59|00:13:27|2694456K||cpu=16,mem=64G,node=1|compute-4-08
2779104_4|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:00:32|2026-12-13T12:14:10|00:13:38||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-08
2779104_4.batch|batch||COMPLETED|0:0|2026-12-13T12:00:32|2026-12-13T12:00:32|2026-12-13T12:14:10|00:13:38|2813936K||cpu=16,mem=64G,node=1|compute-4-08
2779104_5|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:00:32|2026-12-13T12:13:41|00:13:09||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-06
2779104_5.batch|batch||COMPLETED|0:0|2026-12-13T12:00:32|2026-12-13T12:00:32|2026-12-13T12:13:41|00:13:09|2844592K||cpu=16,mem=64G,node=1|compute-4-06
2779104_6|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:00:32|2026-12-13T12:12:29|00:11:57||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-05
2779104_6.batch|batch||COMPLETED|0:0|2026-12-13T12:00:32|2026-12-13T12:00:32|2026-12-13T12:12:29|00:11:57|2566412K||cpu=16,mem=64G,node=1|compute-4-05
2779104_7|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:00:32|2026-12-13T12:17:12|00:16:40||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-05
2779104_7.batch|batch||COMPLETED|0:0|2026-12-13T12:00:32|2026-12-13T12:00:32|2026-12-13T12:17:12|00:16:40|3277M||cpu=16,mem=64G,node=1|compute-4-05
2779104_8|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:00:32|2026-12-13T12:10:19|00:09:47||64G|billing=16,cpu=16,mem=64G,node=1|gpu-5-27
2779104_8.batch|batch||COMPLETED|0:0|2026-12-13T12:00:32|2026-12-13T12:00:32|2026-12-13T12:10:19|00:09:47|2923320K||cpu=16,mem=64G,node=1|gpu-5-27
2779104_9|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:00:32|2026-12-13T12:12:49|00:12:17||64G|billing=16,cpu=16,mem=64G,node=1|gpu-5-26
2779104_9.batch|batch||COMPLETED|0:0|2026-12-13T12:00:32|2026-12-13T12:00:32|2026-12-13T12:12:49|00:12:17|2752392K||cpu=16,mem=64G,node=1|gpu-5-26
2779104_10|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:00:32|2026-12-13T12:15:11|00:14:39||64G|billing=16,cpu=16,mem=64G,node=1|gpu-5-26
2779104_10.batch|batch||COMPLETED|0:0|2026-12-13T12:00:32|2026-12-13T12:00:32|2026-12-13T12:15:11|00:14:39|2897892K||cpu=16,mem=64G,node=1|gpu-5-26
2779104_11|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:00:32|2026-12-13T12:12:27|00:11:55||64G|billing=16,cpu=16,mem=64G,node=1|gpu-5-26
2779104_11.batch|batch||COMPLETED|0:0|2026-12-13T12:00:32|2026-12-13T12:00:32|2026-12-13T12:12:27|00:11:55|2623936K||cpu=16,mem=64G,node=1|gpu-5-26
2779104_12|q_cv1b_runs|long|TIMEOUT|0:0|2026-12-13T12:00:17|2026-12-13T12:10:35|2026-12-13T20:10:47|08:00:12||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-03
2779104_12.batch|batch||CANCELLED|0:15|2026-12-13T12:10:35|2026-12-13T12:10:35|2026-12-13T22:53:21|10:42:46|2175872K||cpu=16,mem=64G,node=1|compute-2-03
2779104_13|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:12:36|2026-12-13T12:24:37|00:12:01||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-05
2779104_13.batch|batch||COMPLETED|0:0|2026-12-13T12:12:36|2026-12-13T12:12:36|2026-12-13T12:24:37|00:12:01|2483576K||cpu=16,mem=64G,node=1|compute-4-05
2779104_14|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:12:36|2026-12-13T12:21:27|00:08:51||64G|billing=16,cpu=16,mem=64G,node=1|gpu-5-27
2779104_14.batch|batch||COMPLETED|0:0|2026-12-13T12:12:36|2026-12-13T12:12:36|2026-12-13T12:21:27|00:08:51|2535656K||cpu=16,mem=64G,node=1|gpu-5-27
2779104_15|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:13:06|2026-12-13T12:27:23|00:14:17||64G|billing=16,cpu=16,mem=64G,node=1|gpu-5-26
2779104_15.batch|batch||COMPLETED|0:0|2026-12-13T12:13:06|2026-12-13T12:13:06|2026-12-13T12:27:23|00:14:17|2547384K||cpu=16,mem=64G,node=1|gpu-5-26
2779104_16|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:13:36|2026-12-13T12:24:37|00:11:01||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-01
2779104_16.batch|batch||COMPLETED|0:0|2026-12-13T12:13:36|2026-12-13T12:13:36|2026-12-13T12:24:37|00:11:01|2486752K||cpu=16,mem=64G,node=1|compute-4-01
2779104_17|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:14:06|2026-12-13T12:25:58|00:11:52||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-06
2779104_17.batch|batch||COMPLETED|0:0|2026-12-13T12:14:06|2026-12-13T12:14:06|2026-12-13T12:25:58|00:11:52|2486492K||cpu=16,mem=64G,node=1|compute-4-06
2779104_18|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:14:06|2026-12-13T12:25:53|00:11:47||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-08
2779104_18.batch|batch||COMPLETED|0:0|2026-12-13T12:14:06|2026-12-13T12:14:06|2026-12-13T12:25:53|00:11:47|2527692K||cpu=16,mem=64G,node=1|compute-4-08
2779104_19|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:14:36|2026-12-13T12:29:19|00:14:43||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-08
2779104_19.batch|batch||COMPLETED|0:0|2026-12-13T12:14:36|2026-12-13T12:14:36|2026-12-13T12:29:19|00:14:43|2516532K||cpu=16,mem=64G,node=1|compute-4-08
2779104_20|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:15:07|2026-12-13T12:26:41|00:11:34||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-01
2779104_20.batch|batch||COMPLETED|0:0|2026-12-13T12:15:07|2026-12-13T12:15:07|2026-12-13T12:26:41|00:11:34|2494356K||cpu=16,mem=64G,node=1|compute-4-01
2779104_21|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:15:37|2026-12-13T12:33:51|00:18:14||64G|billing=16,cpu=16,mem=64G,node=1|gpu-5-26
2779104_21.batch|batch||COMPLETED|0:0|2026-12-13T12:15:37|2026-12-13T12:15:37|2026-12-13T12:33:51|00:18:14|3032668K||cpu=16,mem=64G,node=1|gpu-5-26
2779104_22|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:17:37|2026-12-13T12:29:55|00:12:18||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-05
2779104_22.batch|batch||COMPLETED|0:0|2026-12-13T12:17:37|2026-12-13T12:17:37|2026-12-13T12:29:55|00:12:18|2513716K||cpu=16,mem=64G,node=1|compute-4-05
2779104_23|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:21:39|2026-12-13T12:32:10|00:10:31||64G|billing=16,cpu=16,mem=64G,node=1|gpu-5-27
2779104_23.batch|batch||COMPLETED|0:0|2026-12-13T12:21:39|2026-12-13T12:21:39|2026-12-13T12:32:10|00:10:31|2526596K||cpu=16,mem=64G,node=1|gpu-5-27
2779104_24|q_cv1b_runs|long|COMPLETED|0:0|2026-12-13T12:00:17|2026-12-13T12:24:40|2026-12-13T12:36:01|00:11:21||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-01
2779104_24.batch|batch||COMPLETED|0:0|2026-12-13T12:24:40|2026-12-13T12:24:40|2026-12-13T12:36:01|00:11:21|2552284K||cpu=16,mem=64G,node=1|compute-4-01
```

## work folder culvert_v1

```
$ du -sh /home/mgeldokla/scratch/lisflood/culvert_v1
4.5G	/home/mgeldokla/scratch/lisflood/culvert_v1
```

## tail $LF_WORK/culvert_v1/cv1_sep2023_leominster_20m_sized/w9_stdout.txt

```
missing (or name refused): culvert_v1/cv1_sep2023_leominster_20m_sized/w9_stdout.txt
```

## tail $LF_WORK/culvert_v1/cv1_aug2021_worcester_20m_sized/w9_stdout.txt

```
missing (or name refused): culvert_v1/cv1_aug2021_worcester_20m_sized/w9_stdout.txt
```
