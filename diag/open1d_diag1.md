# Turing diagnostics: open1d_diag1

2026-12-15T21:12:27Z on compute-2-04.int.turing.wpi.edu, job 2786631, repo ed639ff3b2

## disk and quota

```
$ df -h /home/mgeldokla /home/mgeldokla/scratch /home/mgeldokla/scratch/lisflood
Filesystem                                                                                                                                                        Size  Used Avail Use% Mounted on
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/home/1c0b431a-0173-438f-85b5-1dfe3ac805cc     1.8P  1.2P  587T  68% /home
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  587T  68% /scratch
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  587T  68% /scratch
$ readlink -f /home/mgeldokla/scratch
/scratch/mgeldokla
$ quota -s
timeout: failed to run command ‘quota’: Permission denied
$ bash -c du -sh /home/mgeldokla/scratch/lisflood/* 2>/dev/null | sort -h | tail -n 50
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
39G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121518_m0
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
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121518_m0/results/res-0544.Qy': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121518_m0/results/res-0546.elev': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121518_m0/results/res-0544.wd': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121518_m0/results/res-0545.wd': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121518_m0/results/res-0545.Qx': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121518_m0/results/res-0546.wd': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121518_m0/results/res-0545.Qy': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121518_m0/results/res-0546.Qx': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121518_m0/results/res-0544.elev': No such file or directory
9.0T	/home/mgeldokla/scratch/lisflood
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
short* up 1-00:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
short* up 1-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
short* up 1-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
short* up 1-00:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
short* up 1-00:00:00 30 (null) 64+ 512000+
short* up 1-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
short* up 1-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
short* up 1-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
long up 7-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
long up 7-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
long up 7-00:00:00 30 (null) 64+ 512000+
long up 7-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
long up 7-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
long up 7-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
quick up 12:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
quick up 12:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
quick up 12:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
quick up 12:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
quick up 12:00:00 30 (null) 64+ 512000+
quick up 12:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
quick up 12:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
quick up 12:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
research up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
research up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
research up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
research up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
research up infinite 24 (null) 64+ 512000+
research up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
scavenger up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
scavenger up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
scavenger up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
scavenger up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
scavenger up infinite 31 (null) 64+ 512000+
scavenger up infinite 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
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
2786328_[1-7] q_fcd3_forecast_d3_2026121518 short PENDING 0:00 3:00:00 (Priority) gres/gpu:1
2786329_7 q_fcd3_forecast_d3_2026121518_post short PENDING 0:00 8:00:00 (Dependency) N/A
2786329_6 q_fcd3_forecast_d3_2026121518_post short PENDING 0:00 8:00:00 (Dependency) N/A
2786329_5 q_fcd3_forecast_d3_2026121518_post short PENDING 0:00 8:00:00 (Dependency) N/A
2786329_4 q_fcd3_forecast_d3_2026121518_post short PENDING 0:00 8:00:00 (Dependency) N/A
2786329_3 q_fcd3_forecast_d3_2026121518_post short PENDING 0:00 8:00:00 (Dependency) N/A
2786329_2 q_fcd3_forecast_d3_2026121518_post short PENDING 0:00 8:00:00 (Dependency) N/A
2786329_1 q_fcd3_forecast_d3_2026121518_post short PENDING 0:00 8:00:00 (Dependency) N/A
2786329_0 q_fcd3_forecast_d3_2026121518_post short PENDING 0:00 8:00:00 (Dependency) N/A
2786630 flood_queue short PENDING 0:00 45:00 (BeginTime) N/A
2786328_0 q_fcd3_forecast_d3_2026121518 short RUNNING 33:42 3:00:00 gpu-5-11 gres/gpu:1
2786631 q_open1d_diag1 short RUNNING 1:51 30:00 compute-2-04 N/A
array tasks expanded: 18, job records: 12
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2786328 short     mgeldokl      60513          0        292      59216          6       1000
        2786329 short     mgeldokl      60513          0        292      59216          6       1000
        2786330 short     mgeldokl      60513          0        292      59216          6       1000
        2786331 short     mgeldokl      60513          0        292      59216          6       1000
        2786332 short     mgeldokl      60513          0        292      59216          6       1000
        2786333 short     mgeldokl      60513          0        292      59216          6       1000
        2786334 short     mgeldokl      60513          0        292      59216          6       1000
        2786335 short     mgeldokl      60513          0        292      59216          6       1000
        2786336 short     mgeldokl      60513          0        292      59216          6       1000
        2786630 short     mgeldokl      60221          0          0      59216          5       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G mixed@
      1 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G allocated@
      2 gpu-4-12 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G mixed@
      1 gpu-4-14 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G reboot^
      7 aswin-02 EPYC-7543 (null) reboot^
      4 compute-2-01 EPYC-7543,AMD (null) allocated@
      4 compute-2-02 EPYC-7543,AMD (null) mixed@
      3 compute-3-01 EPYC-9654,AMD (null) allocated@
      5 compute-3-02 EPYC-9654,AMD (null) mixed@
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G mixed@
      2 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G reboot^
      2 compute-4-01 Intel,6767P (null) allocated@
      5 compute-4-02 Intel,6767P (null) mixed@
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G reboot^
      9 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed@
      3 gpu-5-41 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G reboot^
      1 gpu-6-06 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G allocated@
     18 gpu-6-01 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed@
      1 gpu-6-17 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G reboot^
      1 $ sinfo -N -p short -o %N %f %G %T --noheader
$ squeue -p short -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2589697 zhuang5 158914 N/A Dependency
2735815_5 egsmith 86606 gres/gpu:1 Dependency
2735815_4 egsmith 86606 gres/gpu:1 Dependency
2735815_3 egsmith 86606 gres/gpu:1 Dependency
2735815_2 egsmith 86606 gres/gpu:1 Dependency
2735815_1 egsmith 86606 gres/gpu:1 Dependency
2735815_0 egsmith 86606 gres/gpu:1 Dependency
2735814_[0-5%2] egsmith 86606 gres/gpu:1 Dependency
2774269_[0-5%6] egsmith 72658 gres/gpu:1 Dependency
2777748 rsaadatifard 65819 gres/gpu:4 Resources
2777749 rsaadatifard 65819 gres/gpu:4 Priority
2783996 mataeikachooei 63972 gres/gpu:1 Priority
2783995 mataeikachooei 63972 gres/gpu:1 Priority
2783994 mataeikachooei 63972 gres/gpu:1 Priority
2783993 mataeikachooei 63972 gres/gpu:1 Priority
2783992 mataeikachooei 63972 gres/gpu:1 Priority
2783991 mataeikachooei 63972 gres/gpu:1 Priority
2783990 mataeikachooei 63972 gres/gpu:1 Priority
2783989 mataeikachooei 63972 gres/gpu:1 Priority
2783988 mataeikachooei 63972 gres/gpu:1 Priority
2783987 mataeikachooei 63972 gres/gpu:1 Priority
2784027 mataeikachooei 63972 gres/gpu:1 Priority
2784026 mataeikachooei 63972 gres/gpu:1 Priority
2784025 mataeikachooei 63972 gres/gpu:1 Priority
2784024 mataeikachooei 63972 gres/gpu:1 Priority
2784023 mataeikachooei 63972 gres/gpu:1 Priority
2784022 mataeikachooei 63972 gres/gpu:1 Priority
2784021 mataeikachooei 63972 gres/gpu:1 Priority
2784020 mataeikachooei 63972 gres/gpu:1 Priority
2784019 mataeikachooei 63972 gres/gpu:1 Priority
2784018 mataeikachooei 63972 gres/gpu:1 Priority
2784017 mataeikachooei 63972 gres/gpu:1 Priority
2784016 mataeikachooei 63972 gres/gpu:1 Priority
2784015 mataeikachooei 63972 gres/gpu:1 Priority
2784014 mataeikachooei 63972 gres/gpu:1 Priority
2784013 mataeikachooei 63972 gres/gpu:1 Priority
2784012 mataeikachooei 63972 gres/gpu:1 Priority
2784011 mataeikachooei 63972 gres/gpu:1 Priority
2784010 mataeikachooei 63972 gres/gpu:1 Priority
2784009 mataeikachooei 63972 gres/gpu:1 Priority
2784008 mataeikachooei 63972 gres/gpu:1 Priority
2784007 mataeikachooei 63972 gres/gpu:1 Priority
2784006 mataeikachooei 63972 gres/gpu:1 Priority
2784005 mataeikachooei 63972 gres/gpu:1 Priority
2784004 mataeikachooei 63972 gres/gpu:1 Priority
2784003 mataeikachooei 63972 gres/gpu:1 Priority
2784002 mataeikachooei 63972 gres/gpu:1 Priority
2784001 mataeikachooei 63972 gres/gpu:1 Priority
2784000 mataeikachooei 63972 gres/gpu:1 Priority
2783999 mataeikachooei 63972 gres/gpu:1 Priority
2783998 mataeikachooei 63972 gres/gpu:1 Priority
2783997 mataeikachooei 63972 gres/gpu:1 Priority
2784213 mataeikachooei 63823 gres/gpu:1 Priority
2784212 mataeikachooei 63823 gres/gpu:1 Priority
2784211 mataeikachooei 63823 gres/gpu:1 Priority
2784210 mataeikachooei 63823 gres/gpu:1 Priority
2784209 mataeikachooei 63823 gres/gpu:1 Priority
2784208 mataeikachooei 63823 gres/gpu:1 Priority
2784915 mataeikachooei 63674 gres/gpu:1 Priority
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2768836 mttimko 86169 N/A Dependency
2786633 afrenk 63317 gres/gpu:1 Priority
2786168 mttimko 55564 N/A BeginTime
2782045 kle6 22515 N/A Dependency
2783456 dsingh1 17295 gres/gpu:1,gres/gpumem:24G Dependency
2786399 kle6 15396 gres/gpu:1 Priority
2786398 kle6 15396 gres/gpu:1 Priority
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
     22 N/A compute-2-01
     15 N/A compute-2-06
     13 N/A compute-2-02
     12 N/A compute-4-02
     12 N/A compute-4-01
     11 N/A compute-2-04
     10 N/A compute-2-08
      7 N/A gpu-5-27
      7 N/A compute-2-03
      5 N/A compute-3-08
      5 N/A compute-3-05
      5 N/A compute-2-07
      4 gres/gpu:1 gpu-4-11
      4 N/A compute-3-03
      4 N/A compute-2-05
      3 gres/gpu:L40S:1 gpu-5-27
      3 gres/gpu:L40S:1 gpu-5-25
      3 gres/gpu:1 gpu-5-28
      3 gres/gpu:1 gpu-5-24
      3 gres/gpu:1 gpu-5-23
      3 gres/gpu:1 gpu-5-22
      3 gres/gpu:1 gpu-4-15
      3 N/A compute-3-06
      3 N/A compute-3-01
      2 gres/gpu:H100:1 gpu-5-11
      2 gres/gpu:1,gres/gpumem:45G gpu-4-12
      2 gres/gpu:1 whitehill-0-02
      2 gres/gpu:1 gpu-6-19
      2 gres/gpu:1 gpu-6-16
      2 gres/gpu:1 gpu-6-15
$ sinfo -p short -N -o %N %G %C %T --noheader
aswin-02 (null) 0/0/64/64 reboot^
aswin-03 (null) 0/0/64/64 reboot^
aswin-04 (null) 0/0/64/64 reboot^
aswin-05 (null) 0/0/64/64 reboot^
aswin-06 (null) 0/0/64/64 reboot^
aswin-07 (null) 0/0/64/64 reboot^
aswin-08 (null) 0/0/64/64 reboot^
compute-2-01 (null) 64/0/0/64 allocated@
compute-2-02 (null) 61/3/0/64 mixed@
compute-2-03 (null) 61/3/0/64 mixed@
compute-2-04 (null) 64/0/0/64 allocated@
compute-2-05 (null) 64/0/0/64 allocated@
compute-2-06 (null) 58/6/0/64 mixed@
compute-2-07 (null) 60/4/0/64 mixed@
compute-2-08 (null) 64/0/0/64 allocated@
compute-3-01 (null) 192/0/0/192 allocated@
compute-3-02 (null) 139/53/0/192 mixed@
compute-3-03 (null) 115/77/0/192 mixed@
compute-3-04 (null) 131/61/0/192 mixed@
compute-3-05 (null) 162/30/0/192 mixed@
compute-3-06 (null) 178/14/0/192 mixed@
compute-3-07 (null) 192/0/0/192 allocated@
compute-3-08 (null) 192/0/0/192 allocated@
compute-4-01 (null) 128/0/0/128 allocated@
compute-4-02 (null) 121/7/0/128 mixed@
compute-4-03 (null) 128/0/0/128 allocated@
compute-4-05 (null) 96/32/0/128 mixed@
compute-4-06 (null) 115/13/0/128 mixed@
compute-4-07 (null) 93/35/0/128 mixed@
compute-4-08 (null) 82/46/0/128 mixed@
gpu-4-11 gpu:A100:4,gpumem:no_consume:80G 64/0/0/64 allocated@
gpu-4-12 gpu:A100:4,gpumem:no_consume:80G 36/28/0/64 mixed@
gpu-4-14 gpu:A100:4,gpumem:no_consume:80G 0/0/64/64 reboot^
gpu-4-15 gpu:A100:4,gpumem:no_consume:80G 52/12/0/64 mixed@
gpu-5-11 gpu:H100:4(S:0-1),gpumem:no_consume:80G 30/98/0/128 mixed@
gpu-5-21 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 14/82/0/96 mixed@
gpu-5-22 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 76/20/0/96 mixed@
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 86/10/0/96 mixed@
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 22/74/0/96 mixed@
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 16/80/0/96 mixed@
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 16/80/0/96 mixed@
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 56/40/0/96 mixed@
gpu-5-28 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 10/86/0/96 mixed@
gpu-5-31 gpu:H200:8(S:0-1),gpumem:no_consume:141G 0/0/128/128 reboot^
gpu-5-32 gpu:H200:8(S:0-1),gpumem:no_consume:141G 0/0/128/128 reboot^
gpu-5-41 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 reboot^
gpu-5-42 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 32/64/0/96 mixed@
gpu-5-43 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 reboot^
gpu-5-44 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 reboot^
gpu-6-01 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed@
gpu-6-02 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 66/30/0/96 mixed@
gpu-6-03 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 10/86/0/96 mixed@
gpu-6-04 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 68/28/0/96 mixed@
gpu-6-05 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 52/44/0/96 mixed@
gpu-6-06 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96/0/0/96 allocated@
gpu-6-07 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 80/16/0/96 mixed@
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 88/8/0/96 mixed@
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed@
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed@
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed@
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed@
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 72/24/0/96 mixed@
gpu-6-14 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed@
gpu-6-15 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed@
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed@
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 reboot^
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 6/90/0/96 mixed@
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed@
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 6/90/0/96 mixed@
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 0/0/96/96 reboot^
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 32/80/0/112 mixed@
```

## sacct 2782517

```
$ sacct -P -j 2782517 --format=JobID,JobName%30,Partition,State,ExitCode,Submit,Start,End,Elapsed,MaxRSS,ReqMem,AllocTRES%60,NodeList
JobID|JobName|Partition|State|ExitCode|Submit|Start|End|Elapsed|MaxRSS|ReqMem|AllocTRES|NodeList
2782517_5|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-14T23:35:38|2026-12-15T00:10:58|00:35:20||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-07
2782517_5.batch|batch||COMPLETED|0:0|2026-12-14T23:35:38|2026-12-14T23:35:38|2026-12-15T00:10:58|00:35:20|5433772K||cpu=16,mem=64G,node=1|compute-2-07
2782517_6|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-14T23:35:38|2026-12-15T00:26:36|00:50:58||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-07
2782517_6.batch|batch||COMPLETED|0:0|2026-12-14T23:35:38|2026-12-14T23:35:38|2026-12-15T00:26:36|00:50:58|5333340K||cpu=16,mem=64G,node=1|compute-2-07
2782517_7|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-14T23:35:38|2026-12-14T23:49:52|00:14:14||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-08
2782517_7.batch|batch||COMPLETED|0:0|2026-12-14T23:35:38|2026-12-14T23:35:38|2026-12-14T23:49:52|00:14:14|3091756K||cpu=16,mem=64G,node=1|compute-2-08
2782517_8|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-14T23:35:38|2026-12-15T00:12:56|00:37:18||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-08
2782517_8.batch|batch||COMPLETED|0:0|2026-12-14T23:35:38|2026-12-14T23:35:38|2026-12-15T00:12:56|00:37:18|3082644K||cpu=16,mem=64G,node=1|compute-2-08
2782517_9|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-14T23:35:38|2026-12-14T23:54:50|00:19:12||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-02
2782517_9.batch|batch||COMPLETED|0:0|2026-12-14T23:35:38|2026-12-14T23:35:38|2026-12-14T23:54:50|00:19:12|3104392K||cpu=16,mem=64G,node=1|compute-2-02
2782517_10|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-14T23:35:38|2026-12-15T00:09:38|00:34:00||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-01
2782517_10.batch|batch||COMPLETED|0:0|2026-12-14T23:35:38|2026-12-14T23:35:38|2026-12-15T00:09:38|00:34:00|5404020K||cpu=16,mem=64G,node=1|compute-2-01
2782517_11|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-14T23:35:38|2026-12-15T00:21:51|00:46:13||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-04
2782517_11.batch|batch||COMPLETED|0:0|2026-12-14T23:35:38|2026-12-14T23:35:38|2026-12-15T00:21:51|00:46:13|5491960K||cpu=16,mem=64G,node=1|compute-2-04
2782517_12|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-14T23:35:38|2026-12-15T00:16:30|00:40:52||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-03
2782517_12.batch|batch||COMPLETED|0:0|2026-12-14T23:35:38|2026-12-14T23:35:38|2026-12-15T00:16:30|00:40:52|5391456K||cpu=16,mem=64G,node=1|compute-2-03
2782517_13|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-14T23:35:38|2026-12-14T23:49:21|00:13:43||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-03
2782517_13.batch|batch||COMPLETED|0:0|2026-12-14T23:35:38|2026-12-14T23:35:38|2026-12-14T23:49:21|00:13:43|3068000K||cpu=16,mem=64G,node=1|compute-2-03
2782517_14|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-14T23:35:38|2026-12-14T23:54:23|00:18:45||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2782517_14.batch|batch||COMPLETED|0:0|2026-12-14T23:35:38|2026-12-14T23:35:38|2026-12-14T23:54:23|00:18:45|5777604K||cpu=16,mem=64G,node=1|compute-3-05
2782517_15|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-14T23:35:38|2026-12-14T23:48:52|00:13:14||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-02
2782517_15.batch|batch||COMPLETED|0:0|2026-12-14T23:35:38|2026-12-14T23:35:38|2026-12-14T23:48:52|00:13:14|3149264K||cpu=16,mem=64G,node=1|compute-4-02
2782517_16|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-14T23:35:38|2026-12-14T23:44:59|00:09:21||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-02
2782517_16.batch|batch||COMPLETED|0:0|2026-12-14T23:35:38|2026-12-14T23:35:38|2026-12-14T23:44:59|00:09:21|3100880K||cpu=16,mem=64G,node=1|compute-4-02
2782517_17|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-14T23:45:15|2026-12-15T00:01:23|00:16:08||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-02
2782517_17.batch|batch||COMPLETED|0:0|2026-12-14T23:45:15|2026-12-14T23:45:15|2026-12-15T00:01:23|00:16:08|5035636K||cpu=16,mem=64G,node=1|compute-4-02
2782517_18|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-14T23:49:18|2026-12-15T00:13:04|00:23:46||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-02
2782517_18.batch|batch||COMPLETED|0:0|2026-12-14T23:49:18|2026-12-14T23:49:18|2026-12-15T00:13:04|00:23:46|5437688K||cpu=16,mem=64G,node=1|compute-4-02
2782517_19|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-14T23:49:49|2026-12-15T01:57:11|02:07:22||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-03
2782517_19.batch|batch||COMPLETED|0:0|2026-12-14T23:49:49|2026-12-14T23:49:49|2026-12-15T01:57:11|02:07:22|4971024K||cpu=16,mem=64G,node=1|compute-2-03
2782517_20|q_open1d_runs|long|FAILED|1:0|2026-12-14T23:29:41|2026-12-14T23:50:19|2026-12-14T23:52:34|00:02:15||64G|billing=16,cpu=16,mem=64G,node=1|gpu-6-02
2782517_20.batch|batch||FAILED|1:0|2026-12-14T23:50:19|2026-12-14T23:50:19|2026-12-14T23:52:34|00:02:15|1476492K||cpu=16,mem=64G,node=1|gpu-6-02
2782517_21|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-14T23:52:51|2026-12-15T00:07:53|00:15:02||64G|billing=16,cpu=16,mem=64G,node=1|gpu-6-02
2782517_21.batch|batch||COMPLETED|0:0|2026-12-14T23:52:51|2026-12-14T23:52:51|2026-12-15T00:07:53|00:15:02|5205684K||cpu=16,mem=64G,node=1|gpu-6-02
2782517_22|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-14T23:54:52|2026-12-15T00:44:06|00:49:14||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-02
2782517_22.batch|batch||COMPLETED|0:0|2026-12-14T23:54:52|2026-12-14T23:54:52|2026-12-15T00:44:06|00:49:14|3146580K||cpu=16,mem=64G,node=1|compute-2-02
2782517_23|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-14T23:54:52|2026-12-15T00:13:11|00:18:19||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2782517_23.batch|batch||COMPLETED|0:0|2026-12-14T23:54:52|2026-12-14T23:54:52|2026-12-15T00:13:11|00:18:19|5519400K||cpu=16,mem=64G,node=1|compute-3-05
2782517_24|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T00:01:27|2026-12-15T00:13:44|00:12:17||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-02
2782517_24.batch|batch||COMPLETED|0:0|2026-12-15T00:01:27|2026-12-15T00:01:27|2026-12-15T00:13:44|00:12:17|3935448K||cpu=16,mem=64G,node=1|compute-4-02
2782517_25|q_open1d_runs|long|FAILED|1:0|2026-12-14T23:29:41|2026-12-15T00:08:02|2026-12-15T00:10:13|00:02:11||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-07
2782517_25.batch|batch||FAILED|1:0|2026-12-15T00:08:02|2026-12-15T00:08:02|2026-12-15T00:10:13|00:02:11|1570016K||cpu=16,mem=64G,node=1|compute-3-07
2782517_26|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T00:10:04|2026-12-15T00:35:21|00:25:17||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-01
2782517_26.batch|batch||COMPLETED|0:0|2026-12-15T00:10:04|2026-12-15T00:10:04|2026-12-15T00:35:21|00:25:17|3586976K||cpu=16,mem=64G,node=1|compute-2-01
2782517_27|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T00:10:34|2026-12-15T00:30:54|00:20:20||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-07
2782517_27.batch|batch||COMPLETED|0:0|2026-12-15T00:10:34|2026-12-15T00:10:34|2026-12-15T00:30:54|00:20:20|5122412K||cpu=16,mem=64G,node=1|compute-3-07
2782517_28|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T00:11:05|2026-12-15T00:41:27|00:30:22||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-07
2782517_28.batch|batch||COMPLETED|0:0|2026-12-15T00:11:05|2026-12-15T00:11:05|2026-12-15T00:41:27|00:30:22|4815728K||cpu=16,mem=64G,node=1|compute-2-07
2782517_29|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T00:13:06|2026-12-15T00:55:54|00:42:48||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-08
2782517_29.batch|batch||COMPLETED|0:0|2026-12-15T00:13:06|2026-12-15T00:13:06|2026-12-15T00:55:54|00:42:48|4220880K||cpu=16,mem=64G,node=1|compute-2-08
2782517_30|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T00:13:06|2026-12-15T00:38:28|00:25:22||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-02
2782517_30.batch|batch||COMPLETED|0:0|2026-12-15T00:13:06|2026-12-15T00:13:06|2026-12-15T00:38:28|00:25:22|3669296K||cpu=16,mem=64G,node=1|compute-4-02
2782517_31|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T00:13:37|2026-12-15T00:32:20|00:18:43||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2782517_31.batch|batch||COMPLETED|0:0|2026-12-15T00:13:37|2026-12-15T00:13:37|2026-12-15T00:32:20|00:18:43|5456180K||cpu=16,mem=64G,node=1|compute-3-05
2782517_32|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T00:14:07|2026-12-15T00:30:00|00:15:53||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-02
2782517_32.batch|batch||COMPLETED|0:0|2026-12-15T00:14:07|2026-12-15T00:14:07|2026-12-15T00:30:00|00:15:53|5031596K||cpu=16,mem=64G,node=1|compute-4-02
2782517_33|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T00:16:40|2026-12-15T00:45:06|00:28:26||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-03
2782517_33.batch|batch||COMPLETED|0:0|2026-12-15T00:16:40|2026-12-15T00:16:40|2026-12-15T00:45:06|00:28:26|4720608K||cpu=16,mem=64G,node=1|compute-2-03
2782517_34|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T00:22:14|2026-12-15T01:06:32|00:44:18||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-04
2782517_34.batch|batch||COMPLETED|0:0|2026-12-15T00:22:14|2026-12-15T00:22:14|2026-12-15T01:06:32|00:44:18|4632352K||cpu=16,mem=64G,node=1|compute-2-04
2782517_35|q_open1d_runs|long|FAILED|1:0|2026-12-14T23:29:41|2026-12-15T00:26:47|2026-12-15T00:30:46|00:03:59||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-07
2782517_35.batch|batch||FAILED|1:0|2026-12-15T00:26:47|2026-12-15T00:26:47|2026-12-15T00:30:46|00:03:59|1202216K||cpu=16,mem=64G,node=1|compute-2-07
2782517_36|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T00:30:20|2026-12-15T00:44:19|00:13:59||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-02
2782517_36.batch|batch||COMPLETED|0:0|2026-12-15T00:30:20|2026-12-15T00:30:20|2026-12-15T00:44:19|00:13:59|4558664K||cpu=16,mem=64G,node=1|compute-4-02
2782517_37|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T00:30:50|2026-12-15T01:14:45|00:43:55||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-07
2782517_37.batch|batch||COMPLETED|0:0|2026-12-15T00:30:50|2026-12-15T00:30:50|2026-12-15T01:14:45|00:43:55|5336644K||cpu=16,mem=64G,node=1|compute-2-07
2782517_38|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T00:31:21|2026-12-15T00:53:10|00:21:49||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-07
2782517_38.batch|batch||COMPLETED|0:0|2026-12-15T00:31:21|2026-12-15T00:31:21|2026-12-15T00:53:10|00:21:49|5439980K||cpu=16,mem=64G,node=1|compute-3-07
2782517_39|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T00:32:22|2026-12-15T01:28:10|00:55:48||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2782517_39.batch|batch||COMPLETED|0:0|2026-12-15T00:32:22|2026-12-15T00:32:22|2026-12-15T01:28:10|00:55:48|5384772K||cpu=16,mem=64G,node=1|compute-3-05
2782517_40|q_open1d_runs|long|FAILED|1:0|2026-12-14T23:29:41|2026-12-15T00:35:24|2026-12-15T00:39:01|00:03:37||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-01
2782517_40.batch|batch||FAILED|1:0|2026-12-15T00:35:24|2026-12-15T00:35:24|2026-12-15T00:39:01|00:03:37|1214964K||cpu=16,mem=64G,node=1|compute-2-01
2782517_41|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T00:38:57|2026-12-15T01:07:27|00:28:30||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-02
2782517_41.batch|batch||COMPLETED|0:0|2026-12-15T00:38:57|2026-12-15T00:38:57|2026-12-15T01:07:27|00:28:30|5454952K||cpu=16,mem=64G,node=1|compute-4-02
2782517_42|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T00:39:28|2026-12-15T01:09:35|00:30:07||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-01
2782517_42.batch|batch||COMPLETED|0:0|2026-12-15T00:39:28|2026-12-15T00:39:28|2026-12-15T01:09:35|00:30:07|5472160K||cpu=16,mem=64G,node=1|compute-2-01
2782517_43|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T00:41:29|2026-12-15T01:05:04|00:23:35||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-07
2782517_43.batch|batch||COMPLETED|0:0|2026-12-15T00:41:29|2026-12-15T00:41:29|2026-12-15T01:05:04|00:23:35|5456816K||cpu=16,mem=64G,node=1|compute-2-07
2782517_44|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T00:44:32|2026-12-15T01:49:40|01:05:08||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-02
2782517_44.batch|batch||COMPLETED|0:0|2026-12-15T00:44:32|2026-12-15T00:44:32|2026-12-15T01:49:40|01:05:08|4469976K||cpu=16,mem=64G,node=1|compute-2-02
2782517_45|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T00:44:32|2026-12-15T00:58:47|00:14:15||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-02
2782517_45.batch|batch||COMPLETED|0:0|2026-12-15T00:44:32|2026-12-15T00:44:32|2026-12-15T00:58:47|00:14:15|4628596K||cpu=16,mem=64G,node=1|compute-4-02
2782517_46|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T00:45:33|2026-12-15T01:16:33|00:31:00||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-03
2782517_46.batch|batch||COMPLETED|0:0|2026-12-15T00:45:33|2026-12-15T00:45:33|2026-12-15T01:16:33|00:31:00|5449244K||cpu=16,mem=64G,node=1|compute-2-03
2782517_47|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T00:53:40|2026-12-15T01:21:32|00:27:52||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-08
2782517_47.batch|batch||COMPLETED|0:0|2026-12-15T00:53:40|2026-12-15T00:53:40|2026-12-15T01:21:32|00:27:52|4973988K||cpu=16,mem=64G,node=1|compute-2-08
2782517_48|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T00:56:12|2026-12-15T01:46:37|00:50:25||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-08
2782517_48.batch|batch||COMPLETED|0:0|2026-12-15T00:56:12|2026-12-15T00:56:12|2026-12-15T01:46:37|00:50:25|5410544K||cpu=16,mem=64G,node=1|compute-2-08
2782517_49|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T00:59:15|2026-12-15T01:16:33|00:17:18||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-02
2782517_49.batch|batch||COMPLETED|0:0|2026-12-15T00:59:15|2026-12-15T00:59:15|2026-12-15T01:16:33|00:17:18|5415744K||cpu=16,mem=64G,node=1|compute-4-02
2782517_50|q_open1d_runs|long|FAILED|1:0|2026-12-14T23:29:41|2026-12-15T01:05:19|2026-12-15T01:08:50|00:03:31||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-07
2782517_50.batch|batch||FAILED|1:0|2026-12-15T01:05:19|2026-12-15T01:05:19|2026-12-15T01:08:50|00:03:31|1169300K||cpu=16,mem=64G,node=1|compute-2-07
2782517_51|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T01:06:50|2026-12-15T01:37:39|00:30:49||64G|billing=16,cpu=16,mem=64G,node=1|gpu-6-18
2782517_51.batch|batch||COMPLETED|0:0|2026-12-15T01:06:50|2026-12-15T01:06:50|2026-12-15T01:37:39|00:30:49|5933820K||cpu=16,mem=64G,node=1|gpu-6-18
2782517_52|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T01:07:51|2026-12-15T01:23:19|00:15:28||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-02
2782517_52.batch|batch||COMPLETED|0:0|2026-12-15T01:07:51|2026-12-15T01:07:51|2026-12-15T01:23:19|00:15:28|3716396K||cpu=16,mem=64G,node=1|compute-4-02
2782517_53|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T01:08:52|2026-12-15T01:57:52|00:49:00||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-07
2782517_53.batch|batch||COMPLETED|0:0|2026-12-15T01:08:52|2026-12-15T01:08:52|2026-12-15T01:57:52|00:49:00|5434544K||cpu=16,mem=64G,node=1|compute-2-07
2782517_54|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T01:09:52|2026-12-15T01:40:10|00:30:18||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-01
2782517_54.batch|batch||COMPLETED|0:0|2026-12-15T01:09:52|2026-12-15T01:09:52|2026-12-15T01:40:10|00:30:18|5276140K||cpu=16,mem=64G,node=1|compute-2-01
2782517_55|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T01:14:56|2026-12-15T01:44:06|00:29:10||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-07
2782517_55.batch|batch||COMPLETED|0:0|2026-12-15T01:14:56|2026-12-15T01:14:56|2026-12-15T01:44:06|00:29:10|4288080K||cpu=16,mem=64G,node=1|compute-2-07
2782517_56|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T01:16:57|2026-12-15T01:53:18|00:36:21||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-03
2782517_56.batch|batch||COMPLETED|0:0|2026-12-15T01:16:57|2026-12-15T01:16:57|2026-12-15T01:53:18|00:36:21|4491924K||cpu=16,mem=64G,node=1|compute-2-03
2782517_57|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T01:16:57|2026-12-15T01:31:38|00:14:41||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-02
2782517_57.batch|batch||COMPLETED|0:0|2026-12-15T01:16:57|2026-12-15T01:16:57|2026-12-15T01:31:38|00:14:41|4484344K||cpu=16,mem=64G,node=1|compute-4-02
2782517_58|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T01:22:01|2026-12-15T01:48:11|00:26:10||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-08
2782517_58.batch|batch||COMPLETED|0:0|2026-12-15T01:22:01|2026-12-15T01:22:01|2026-12-15T01:48:11|00:26:10|5190060K||cpu=16,mem=64G,node=1|compute-2-08
2782517_59|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T01:23:32|2026-12-15T01:41:50|00:18:18||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-02
2782517_59.batch|batch||COMPLETED|0:0|2026-12-15T01:23:32|2026-12-15T01:23:32|2026-12-15T01:41:50|00:18:18|3366152K||cpu=16,mem=64G,node=1|compute-4-02
2782517_60|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T01:28:36|2026-12-15T02:20:43|00:52:07||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-04
2782517_60.batch|batch||COMPLETED|0:0|2026-12-15T01:28:36|2026-12-15T01:28:36|2026-12-15T02:20:43|00:52:07|4705624K||cpu=16,mem=64G,node=1|compute-2-04
2782517_61|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T01:31:39|2026-12-15T01:46:56|00:15:17||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-02
2782517_61.batch|batch||COMPLETED|0:0|2026-12-15T01:31:39|2026-12-15T01:31:39|2026-12-15T01:46:56|00:15:17|4663864K||cpu=16,mem=64G,node=1|compute-4-02
2782517_62|q_open1d_runs|long|FAILED|1:0|2026-12-14T23:29:41|2026-12-15T01:37:43|2026-12-15T01:42:11|00:04:28||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2782517_62.batch|batch||FAILED|1:0|2026-12-15T01:37:43|2026-12-15T01:37:43|2026-12-15T01:42:11|00:04:28|1262556K||cpu=16,mem=64G,node=1|compute-3-05
2782517_63|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T01:40:15|2026-12-15T02:08:04|00:27:49||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-01
2782517_63.batch|batch||COMPLETED|0:0|2026-12-15T01:40:15|2026-12-15T01:40:15|2026-12-15T02:08:04|00:27:49|5344M||cpu=16,mem=64G,node=1|compute-2-01
2782517_64|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T01:42:17|2026-12-15T02:19:11|00:36:54||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-02
2782517_64.batch|batch||COMPLETED|0:0|2026-12-15T01:42:17|2026-12-15T01:42:17|2026-12-15T02:19:11|00:36:54|5424124K||cpu=16,mem=64G,node=1|compute-4-02
2782517_65|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T01:42:17|2026-12-15T02:04:43|00:22:26||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2782517_65.batch|batch||COMPLETED|0:0|2026-12-15T01:42:17|2026-12-15T01:42:17|2026-12-15T02:04:43|00:22:26|5251964K||cpu=16,mem=64G,node=1|compute-3-05
2782517_66|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T01:44:19|2026-12-15T02:55:58|01:11:39||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-07
2782517_66.batch|batch||COMPLETED|0:0|2026-12-15T01:44:19|2026-12-15T01:44:19|2026-12-15T02:55:58|01:11:39|5134332K||cpu=16,mem=64G,node=1|compute-2-07
2782517_67|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T01:46:51|2026-12-15T02:58:31|01:11:40||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-08
2782517_67.batch|batch||COMPLETED|0:0|2026-12-15T01:46:51|2026-12-15T01:46:51|2026-12-15T02:58:31|01:11:40|5380844K||cpu=16,mem=64G,node=1|compute-2-08
2782517_68|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T01:47:22|2026-12-15T02:06:46|00:19:24||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-02
2782517_68.batch|batch||COMPLETED|0:0|2026-12-15T01:47:22|2026-12-15T01:47:22|2026-12-15T02:06:46|00:19:24|5471212K||cpu=16,mem=64G,node=1|compute-4-02
2782517_69|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T01:48:23|2026-12-15T02:17:59|00:29:36||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-08
2782517_69.batch|batch||COMPLETED|0:0|2026-12-15T01:48:23|2026-12-15T01:48:23|2026-12-15T02:17:59|00:29:36|5417096K||cpu=16,mem=64G,node=1|compute-2-08
2782517_70|q_open1d_runs|long|FAILED|1:0|2026-12-14T23:29:41|2026-12-15T01:49:54|2026-12-15T01:53:57|00:04:03||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-02
2782517_70.batch|batch||FAILED|1:0|2026-12-15T01:49:54|2026-12-15T01:49:54|2026-12-15T01:53:57|00:04:03|1261072K||cpu=16,mem=64G,node=1|compute-2-02
2782517_71|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T01:53:27|2026-12-15T02:20:06|00:26:39||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-03
2782517_71.batch|batch||COMPLETED|0:0|2026-12-15T01:53:27|2026-12-15T01:53:27|2026-12-15T02:20:06|00:26:39|5325752K||cpu=16,mem=64G,node=1|compute-2-03
2782517_72|q_open1d_runs|long|COMPLETED|0:0|2026-12-14T23:29:41|2026-12-15T01:53:58|2026-12-15T02:41:53|00:47:55||64G|billing=16,cpu=16,mem=64G,node=1|compute-2-02
2782517_72.batch|batch||COMPLETED|0:0|2026-12-15T01:53:58|2026-12-15T01:53:58|2026-12-15T02:41:53|00:47:55|3088568K||cpu=16,mem=64G,node=1|compute-2-02
```

## tail inlets_2782517_5.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2782517_5.out
-rw-r--r-- 1 mgeldokla mgeldokla 3368 Dec 15 00:10 /home/mgeldokla/mass-flood-watch/inlets_2782517_5.out
$ tail -n 40 /home/mgeldokla/mass-flood-watch/inlets_2782517_5.out
/home/mgeldokla/scratch/lisflood/open_base_v1/open1_ev20150929_base/full/features_ev20150929.csv: 6189 segments, 8 positive, 5 sites matched
{
 "run": "../../../../home/mgeldokla/scratch/lisflood/open_base_v1/open1_ev20150929_base/full",
 "storm": "ev20150929",
 "sites": 5,
 "rule": {
  "share": 0.01438035223784133,
  "site_recall": 0.2,
  "lift": 7.812310513800903
 },
 "fss": {
  "100": 0.022431690719043718,
  "300": 0.048782151388196415,
  "1000": 0.10371628578492742
 },
 "fss_useful": 0.5012194967130199,
 "recall_at": {
  "0.01": 0.2,
  "0.02": 0.2,
  "0.03": 0.2,
  "0.05": 0.2,
  "0.1": 0.2
 },
 "pr_auc": {
  "seg": 0.013501117029083576,
  "seg_chance": 0.0012926159314913556,
  "site": 0.006788701100114881,
  "site_chance": 0.0008082767539605561
 }
}
41M	/home/mgeldokla/scratch/lisflood/open_base_v1/work_open1_ev20150929_base/run_ev20150929_proto_open1_ev20150929_base/out
total 26
drwxr-xr-x  3 mgeldokla mgeldokla     6 Dec 15 00:10 .
drwxrwxr-x 52 mgeldokla mgeldokla    50 Dec 15 00:10 ..
-rw-r--r--  1 mgeldokla mgeldokla     3 Dec 15 00:10 DONE
-rw-r--r--  1 mgeldokla mgeldokla  4674 Dec 15 00:10 flood_meta.json
drwxr-xr-x  3 mgeldokla mgeldokla    11 Dec 15 00:10 full
-rw-r--r--  1 mgeldokla mgeldokla  1869 Dec 15 00:09 points.json
-rw-r--r--  1 mgeldokla mgeldokla 12673 Dec 15 00:10 score_v2.json
-rw-r--r--  1 mgeldokla mgeldokla  5454 Dec 15 00:08 w9_tail.txt
```
