# Turing diagnostics: open1d_diag2

2026-12-17T12:34:23Z on compute-2-01.int.turing.wpi.edu, job 2794772, repo e9b0e02568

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
timeout: failed to run command ‘quota’: Permission denied
$ bash -c du -sh /home/mgeldokla/scratch/lisflood/* 2>/dev/null | sort -h | tail -n 50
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
9.1T	/home/mgeldokla/scratch/lisflood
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
short* up 1-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
short* up 1-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
short* up 1-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
short* up 1-00:00:00 30 (null) 64+ 512000+
short* up 1-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
short* up 1-00:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
short* up 1-00:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
short* up 1-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
long up 7-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
long up 7-00:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
long up 7-00:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
long up 7-00:00:00 30 (null) 64+ 512000+
long up 7-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
long up 7-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
quick up 12:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
quick up 12:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
quick up 12:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
quick up 12:00:00 30 (null) 64+ 512000+
quick up 12:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
quick up 12:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
quick up 12:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
quick up 12:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
research up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
research up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
research up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
research up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
research up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
research up infinite 24 (null) 64+ 512000+
scavenger up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
scavenger up infinite 8 gpu:A30:4(S:0-1),gpumem:no_consume:24G 96 244140
scavenger up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
scavenger up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
scavenger up infinite 31 (null) 64+ 512000+
scavenger up infinite 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
scavenger up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
scavenger up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
scavenger up infinite 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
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
2794766 flood_queue short PENDING 0:00 45:00 (BeginTime) N/A
2794771_7 q_fcd3_forecast_d3_2026121618_post short PENDING 0:00 8:00:00 (Dependency) N/A
2794771_6 q_fcd3_forecast_d3_2026121618_post short PENDING 0:00 8:00:00 (Dependency) N/A
2794771_5 q_fcd3_forecast_d3_2026121618_post short PENDING 0:00 8:00:00 (Dependency) N/A
2794771_4 q_fcd3_forecast_d3_2026121618_post short PENDING 0:00 8:00:00 (Dependency) N/A
2794771_3 q_fcd3_forecast_d3_2026121618_post short PENDING 0:00 8:00:00 (Dependency) N/A
2794771_2 q_fcd3_forecast_d3_2026121618_post short PENDING 0:00 8:00:00 (Dependency) N/A
2794771_1 q_fcd3_forecast_d3_2026121618_post short PENDING 0:00 8:00:00 (Dependency) N/A
2794769_7 q_fcd3_forecast_d3_2026121706_post short PENDING 0:00 8:00:00 (Dependency) N/A
2794769_6 q_fcd3_forecast_d3_2026121706_post short PENDING 0:00 8:00:00 (Dependency) N/A
2794769_5 q_fcd3_forecast_d3_2026121706_post short PENDING 0:00 8:00:00 (Dependency) N/A
2794769_4 q_fcd3_forecast_d3_2026121706_post short PENDING 0:00 8:00:00 (Dependency) N/A
2794769_3 q_fcd3_forecast_d3_2026121706_post short PENDING 0:00 8:00:00 (Dependency) N/A
2794769_2 q_fcd3_forecast_d3_2026121706_post short PENDING 0:00 8:00:00 (Dependency) N/A
2794769_1 q_fcd3_forecast_d3_2026121706_post short PENDING 0:00 8:00:00 (Dependency) N/A
2794771_0 q_fcd3_forecast_d3_2026121618_post short PENDING 0:00 8:00:00 (Dependency) N/A
2794770_[0-7] q_fcd3_forecast_d3_2026121618 short PENDING 0:00 3:00:00 (ReqNodeNotAvail, May be reserved for other job) gres/gpu:1
2794769_0 q_fcd3_forecast_d3_2026121706_post short PENDING 0:00 8:00:00 (Dependency) N/A
2794768_[0-7] q_fcd3_forecast_d3_2026121706 short PENDING 0:00 3:00:00 (ReqNodeNotAvail, May be reserved for other job) gres/gpu:1
2794772 q_open1d_diag2 short RUNNING 1:07 30:00 compute-2-01 N/A
array tasks expanded: 34, job records: 20
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2794766 short     mgeldokl      60221          0          0      59216          5       1000
        2794768 short     mgeldokl      60221          0          0      59216          6       1000
        2794769 short     mgeldokl      60221          0          0      59216          6       1000
        2794770 short     mgeldokl      60221          0          0      59216          6       1000
        2794771 short     mgeldokl      60221          0          0      59216          6       1000
        2794773 short     mgeldokl      60221          0          0      59216          6       1000
        2794774 short     mgeldokl      60221          0          0      59216          6       1000
        2794775 short     mgeldokl      60221          0          0      59216          6       1000
        2794776 short     mgeldokl      60221          0          0      59216          6       1000
        2794777 short     mgeldokl      60221          0          0      59216          6       1000
        2794778 short     mgeldokl      60221          0          0      59216          6       1000
        2794779 short     mgeldokl      60221          0          0      59216          6       1000
        2794780 short     mgeldokl      60221          0          0      59216          6       1000
        2794781 short     mgeldokl      60221          0          0      59216          6       1000
        2794782 short     mgeldokl      60221          0          0      59216          6       1000
        2794783 short     mgeldokl      60221          0          0      59216          6       1000
        2794784 short     mgeldokl      60221          0          0      59216          6       1000
        2794785 short     mgeldokl      60221          0          0      59216          6       1000
        2794786 short     mgeldokl      60221          0          0      59216          6       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G draining@
      4 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G reboot^
      7 aswin-02 EPYC-7543 (null) reboot^
      5 compute-2-01 EPYC-7543,AMD (null) mixed
      3 compute-2-02 EPYC-7543,AMD (null) mixed-
      4 compute-3-04 EPYC-9654,AMD (null) allocated
      4 compute-3-01 EPYC-9654,AMD (null) mixed
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G reboot^
      2 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G reboot^
      1 compute-4-03 Intel,6767P (null) draining@
      6 compute-4-01 Intel,6767P (null) mixed
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G reboot^
      1 gpu-5-25 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G drained
      1 gpu-5-41 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G draining@
      4 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed-
      6 gpu-5-22 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G reboot^
      1 gpu-6-06 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G allocated
      1 gpu-6-17 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G drained
      1 gpu-6-03 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G draining@
      2 gpu-6-05 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed
      3 gpu-6-02 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed-
     12 gpu-6-01 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G reboot^
      1 $ sinfo -N -p short -o %N %f %G %T --noheader
$ squeue -p short -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2589697 zhuang5 158914 N/A Dependency
2735814_[4-5%2] egsmith 98628 gres/gpu:1 JobArrayTaskLimit
2735815_5 egsmith 98628 gres/gpu:1 Dependency
2735815_4 egsmith 98628 gres/gpu:1 Dependency
2735815_3 egsmith 98628 gres/gpu:1 Dependency
2735815_2 egsmith 98628 gres/gpu:1 Dependency
2792009 djschmit 83172 gres/gpu:rtx_pro_6000_b:1 ReqNodeNotAvail, May be reserved for other job
2792008_[2-5] djschmit 83172 gres/gpu:rtx_pro_6000_b:1 ReqNodeNotAvail, May be reserved for other job
2791212 vajagadeesh 76304 N/A Dependency
2791211 vajagadeesh 76304 N/A Dependency
2789854 pge1 68835 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2789855 pge1 68835 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791565_[0-2%3] nbpulsone 66798 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791385 mliu5 66673 N/A Dependency
2791384 mliu5 66673 N/A Dependency
2781477 rsaadatifard 64923 gres/gpu:4 ReqNodeNotAvail, May be reserved for other job
2781478 rsaadatifard 64923 gres/gpu:4 ReqNodeNotAvail, May be reserved for other job
2794753 klin5 64502 gres/gpu:1,gres/gpumem:80G None
2794755 klin5 64502 gres/gpu:1,gres/gpumem:80G Priority
2794757 klin5 64502 gres/gpu:1,gres/gpumem:80G Priority
2794759 klin5 64502 gres/gpu:1,gres/gpumem:80G Priority
2794761 klin5 64502 gres/gpu:1,gres/gpumem:80G Priority
2794763 klin5 64502 gres/gpu:1,gres/gpumem:80G Priority
2794765 klin5 64502 gres/gpu:1,gres/gpumem:80G Priority
2793580 pge1 64282 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2793581 pge1 64282 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2793582 pge1 64282 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2793583 pge1 64282 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2793584 pge1 64282 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2793585 pge1 64282 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791649 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791650 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791651 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791646 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791647 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791648 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791690 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791689 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791688 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791687 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791686 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791685 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791684 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791683 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791682 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791681 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791680 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791679 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791678 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791677 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791676 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791675 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791674 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791673 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791672 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791671 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791670 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791669 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2791668 mataeikachooei 64133 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2791315 cmdaniel 62841 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2789741_2 egsmith 59219 gres/gpu:1 None
2791047_[3] egsmith 58097 gres/gpu:1 None
2792710 egsmith 55536 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2792774 egsmith 55464 gres/gpu:1 ReqNodeNotAvail, May be reserved for other job
2794741 mttimko 52682 N/A Dependency
2782045 kle6 34221 N/A Dependency
2792475 dsingh1 16754 N/A Dependency
2792435 dsingh1 1 gres/gpu:1 None
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
      9 N/A compute-2-01
      4 N/A compute-3-05
      4 N/A compute-3-03
      3 gres/gpu:1 gpu-5-24
      3 gres/gpu:1 gpu-5-21
      3 N/A compute-4-08
      3 N/A compute-4-07
      3 N/A compute-4-06
      3 N/A compute-3-08
      3 N/A compute-3-04
      3 N/A compute-2-07
      3 N/A compute-2-03
      2 gres/gpu:L40S:1 gpu-5-27
      2 gres/gpu:1 gpu-5-28
      2 N/A compute-4-05
      2 N/A compute-4-02
      2 N/A compute-4-01
      2 N/A compute-3-07
      2 N/A compute-3-02
      2 N/A compute-2-08
      2 N/A compute-2-06
      2 N/A compute-2-04
      1 gres/gpu:rtx_pro_6000_b:2 gpu-6-03
      1 gres/gpu:rtx_pro_6000_b:1,gres/gpumem:75G gpu-6-02
      1 gres/gpu:rtx_pro_6000_b:1 gpu-6-13
      1 gres/gpu:rtx_pro_6000_b:1 gpu-6-02
      1 gres/gpu:1,gres/gpumem:24G gpu-5-28
      1 gres/gpu:1,gres/gpumem:24G gpu-5-24
      1 gres/gpu:1 whitehill-0-02
      1 gres/gpu:1 gpu-6-13
$ sinfo -p short -N -o %N %G %C %T --noheader
aswin-02 (null) 0/0/64/64 reboot^
aswin-03 (null) 0/0/64/64 reboot^
aswin-04 (null) 0/0/64/64 reboot^
aswin-05 (null) 0/0/64/64 reboot^
aswin-06 (null) 0/0/64/64 reboot^
aswin-07 (null) 0/0/64/64 reboot^
aswin-08 (null) 0/0/64/64 reboot^
compute-2-01 (null) 63/1/0/64 mixed
compute-2-02 (null) 48/16/0/64 mixed-
compute-2-03 (null) 63/1/0/64 mixed
compute-2-04 (null) 59/5/0/64 mixed
compute-2-05 (null) 58/6/0/64 mixed
compute-2-06 (null) 43/21/0/64 mixed-
compute-2-07 (null) 51/13/0/64 mixed
compute-2-08 (null) 62/2/0/64 mixed-
compute-3-01 (null) 188/4/0/192 mixed
compute-3-02 (null) 190/2/0/192 mixed
compute-3-03 (null) 180/12/0/192 mixed
compute-3-04 (null) 192/0/0/192 allocated
compute-3-05 (null) 192/0/0/192 allocated
compute-3-06 (null) 192/0/0/192 allocated
compute-3-07 (null) 187/5/0/192 mixed
compute-3-08 (null) 192/0/0/192 allocated
compute-4-01 (null) 120/8/0/128 mixed
compute-4-02 (null) 109/19/0/128 mixed
compute-4-03 (null) 128/0/0/128 draining@
compute-4-05 (null) 98/30/0/128 mixed
compute-4-06 (null) 113/15/0/128 mixed
compute-4-07 (null) 120/8/0/128 mixed
compute-4-08 (null) 114/14/0/128 mixed
gpu-4-11 gpu:A100:4,gpumem:no_consume:80G 0/0/64/64 reboot^
gpu-4-12 gpu:A100:4,gpumem:no_consume:80G 0/0/64/64 reboot^
gpu-4-14 gpu:A100:4,gpumem:no_consume:80G 0/0/64/64 reboot^
gpu-4-15 gpu:A100:4,gpumem:no_consume:80G 0/0/64/64 reboot^
gpu-5-11 gpu:H100:4(S:0-1),gpumem:no_consume:80G 0/0/128/128 reboot^
gpu-5-21 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 18/78/0/96 mixed-
gpu-5-22 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 reboot^
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 reboot^
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 26/70/0/96 mixed-
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 drained
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 reboot^
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 24/72/0/96 mixed-
gpu-5-28 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 16/80/0/96 mixed-
gpu-5-31 gpu:H200:8(S:0-1),gpumem:no_consume:141G 0/0/128/128 reboot^
gpu-5-32 gpu:H200:8(S:0-1),gpumem:no_consume:141G 0/0/128/128 reboot^
gpu-5-41 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 48/0/48/96 draining@
gpu-5-42 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 reboot^
gpu-5-43 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 reboot^
gpu-5-44 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 reboot^
gpu-6-01 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 reboot^
gpu-6-02 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 80/16/0/96 mixed-
gpu-6-03 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/0/88/96 draining@
gpu-6-04 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 80/16/0/96 mixed-
gpu-6-05 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 72/24/0/96 mixed
gpu-6-06 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96/0/0/96 allocated
gpu-6-07 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 80/16/0/96 mixed
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 reboot^
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 reboot^
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 reboot^
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 reboot^
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 reboot^
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 72/24/0/96 mixed-
gpu-6-14 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 reboot^
gpu-6-15 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 reboot^
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 reboot^
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 drained
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 reboot^
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 reboot^
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 reboot^
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 0/0/96/96 reboot^
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 26/0/86/112 draining@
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

## tail inlets_2782517_20.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2782517_20.out
-rw-r--r-- 1 mgeldokla mgeldokla 3564 Dec 14 23:52 /home/mgeldokla/mass-flood-watch/inlets_2782517_20.out
$ tail -n 60 /home/mgeldokla/mass-flood-watch/inlets_2782517_20.out
code 7c1aee215f017f6c5fa49aff0446d9f59e77e59d in /home/mgeldokla/scratch/lisflood/code_7c1aee215f017f6c5fa49aff0446d9f59e77e59d
== task 20: open1_ev20200607_base (ev20200607, base) box 156000,905000,176000,925000 hours 31
BOX=156000,905000,176000,925000
HOURS=31
LF_CHAN_ENFORCE=1
LF_CN_AMC=II
LF_CN_SCALE=0.88
LF_INFIL_MMH=2
LF_LOSS=cn
LF_NOTCH_FIX=1
LF_PARITY=1
LF_PHASE=1
LF_QOUT=1
LF_VOUT=1
NAME=open1_ev20200607_base
RES=20
RESULTS_ROOT=open_base_v1
STORM=ev20200607
CPU build /home/mgeldokla/scratch/lisflood/build_cpu/lisflood
23:50:26 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
{'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}

real	2m6.711s
user	1m29.951s
sys	0m23.979s
23:50:30 w9 LISFLOOD-FP benchmark: ev20200607_proto_open1_ev20200607_base box (156000.0, 905000.0, 176000.0, 925000.0) res 20.0 m, 31 h from 2020-06-07T13:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
23:50:30 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
23:50:30 probe: {'quadrants': {'NW': 0.05369, 'NE': 0.00894, 'SW': 0.00894, 'SE': 0.00031}, 'flip_y': False, 'flip_x': False, 'scale': 1.0, 'probe_B_ratio': 1.0, 'convention': 'forward'}
23:50:31 elevation: 4 tiles of 10 m
23:50:31 edges (raw DEM at RES): N: nan 0, z 151.9..388.2, median 284.0, >1 m below inner 174 | S: nan 0, z 133.0..365.8, median 245.3, >1 m below inner 185 | W: nan 0, z 214.0..378.0, median 309.4, >1 m below inner 246 | E: nan 0, z 122.6..309.4, median 187.6, >1 m below inner 430
23:50:31 row 0 (north edge) every 20th cell: 314.8 278.6 281.2 282.4 278.9 295.6 305.5 305.7 324.3 339.9 324.9 340.1 387.8 369.7 334.2 345.2 352.2 339.7 337.5 333.2 327.7 330.5 352.1 345.8 311.3 292.1 283.3 259.1 245.7 230.4 228.6 254.7 273.9 288.3 288.5 293.4 269.2 265.7 234.5 214.5 203.3 161.6 181.0 201.6 195.2 186.1 209.4 193.6 190.7 190.0
23:50:31 row 1 every 20th cell: 317.4 278.5 281.1 282.7 278.7 295.4 305.2 305.8 324.5 342.3 324.3 338.8 387.2 368.5 333.8 344.5 351.8 340.8 339.6 333.2 326.3 332.8 352.4 345.7 313.0 292.8 284.4 259.8 242.7 229.8 228.6 251.5 272.7 286.9 286.6 292.9 269.4 264.8 235.6 214.3 202.3 161.7 182.8 201.8 195.9 185.1 209.8 194.3 192.1 190.8
23:50:31 grid 1000 x 1000 = 1.00 M cells at 20 m; sea 0.0%
23:50:32 NLCD impervious: 4/4 tiles, mean 5.7% paved
23:50:32 channels: 37,128 cells burnt, mean 0.12 m (volume-equivalent)
23:50:32 crossings: 408 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 93 notches joined to their outlet (186 cells)
23:50:34 LF_CHAN_ENFORCE=1: 6,269 of 38,474 channel cells lowered (mean 0.55 m, max 9.39 m, cap 10.0 m), 12 corner steps closed
23:50:35 depressions (4-connected): 17,674 cells carved (mean 0.24 m, max 3.93 m), 23 basins deeper than the cap kept, 1s
23:50:35 LF_LOSS=cn: AMC II, mean CN 62.9 (HSG A-D + NLCD impervious)
23:52:34 LF_PHASE: 0.0% of the precipitation frozen (max 0.0 mm water as snow), min 2 m temperature None C; 0 of 0 wet hours without a temperature (kept as rain)
23:52:34 rain: max 0 mm, mean 0 mm over 31 h; missing []
no rain data at all; refusing to run a dry storm
FAILED: w9
```

## tail inlets_2782517_25.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2782517_25.out
-rw-r--r-- 1 mgeldokla mgeldokla 3565 Dec 15 00:10 /home/mgeldokla/mass-flood-watch/inlets_2782517_25.out
$ tail -n 60 /home/mgeldokla/mass-flood-watch/inlets_2782517_25.out
code 7c1aee215f017f6c5fa49aff0446d9f59e77e59d in /home/mgeldokla/scratch/lisflood/code_7c1aee215f017f6c5fa49aff0446d9f59e77e59d
== task 25: open1_ev20210731_base (ev20210731, base) box 157000,905000,177000,925000 hours 24
BOX=157000,905000,177000,925000
HOURS=24
LF_CHAN_ENFORCE=1
LF_CN_AMC=II
LF_CN_SCALE=0.88
LF_INFIL_MMH=2
LF_LOSS=cn
LF_NOTCH_FIX=1
LF_PARITY=1
LF_PHASE=1
LF_QOUT=1
LF_VOUT=1
NAME=open1_ev20210731_base
RES=20
RESULTS_ROOT=open_base_v1
STORM=ev20210731
CPU build /home/mgeldokla/scratch/lisflood/build_cpu/lisflood
00:08:11 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
{'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}

real	2m1.287s
user	1m33.081s
sys	0m23.784s
00:08:14 w9 LISFLOOD-FP benchmark: ev20210731_proto_open1_ev20210731_base box (157000.0, 905000.0, 177000.0, 925000.0) res 20.0 m, 24 h from 2021-07-31T11:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
00:08:14 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
00:08:14 probe: {'quadrants': {'NW': 0.05369, 'NE': 0.00894, 'SW': 0.00894, 'SE': 0.00031}, 'flip_y': False, 'flip_x': False, 'scale': 1.0, 'probe_B_ratio': 1.0, 'convention': 'forward'}
00:08:16 elevation: 4 tiles of 10 m
00:08:16 edges (raw DEM at RES): N: nan 0, z 119.7..388.2, median 282.9, >1 m below inner 173 | S: nan 0, z 116.2..365.8, median 245.0, >1 m below inner 189 | W: nan 0, z 235.6..368.0, median 282.0, >1 m below inner 133 | E: nan 0, z 109.4..240.4, median 182.0, >1 m below inner 321
00:08:16 row 0 (north edge) every 20th cell: 280.4 279.6 291.6 303.2 304.6 326.1 324.2 332.4 332.5 353.0 368.4 345.9 334.3 349.3 342.1 337.1 333.4 332.6 339.9 331.3 348.7 328.2 293.0 283.5 276.9 257.8 234.7 234.1 233.9 296.6 279.9 299.1 293.6 279.6 266.7 243.0 225.0 205.9 163.4 166.8 187.9 194.8 187.7 195.7 221.0 186.2 192.2 162.6 131.7 137.6
00:08:16 row 1 every 20th cell: 279.3 279.8 290.7 304.5 305.3 325.6 323.9 335.0 331.9 351.9 367.9 345.3 333.7 348.9 341.7 337.1 333.5 332.6 338.4 334.5 348.6 328.9 291.0 285.0 277.0 258.8 233.6 229.2 231.9 291.1 275.3 298.5 293.8 279.6 264.6 243.4 222.6 203.4 163.5 164.7 189.1 195.7 188.2 195.5 220.9 186.8 193.2 162.6 130.1 136.7
00:08:16 grid 1000 x 1000 = 1.00 M cells at 20 m; sea 0.0%
00:08:17 NLCD impervious: 4/4 tiles, mean 7.1% paved
00:08:18 channels: 37,072 cells burnt, mean 0.13 m (volume-equivalent)
00:08:18 crossings: 424 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 101 notches joined to their outlet (202 cells)
00:08:19 LF_CHAN_ENFORCE=1: 6,073 of 38,475 channel cells lowered (mean 0.52 m, max 9.39 m, cap 10.0 m), 11 corner steps closed
00:08:21 depressions (4-connected): 17,420 cells carved (mean 0.24 m, max 3.93 m), 25 basins deeper than the cap kept, 1s
00:08:21 LF_LOSS=cn: AMC II, mean CN 63.1 (HSG A-D + NLCD impervious)
00:10:12 LF_PHASE: 0.0% of the precipitation frozen (max 0.0 mm water as snow), min 2 m temperature None C; 0 of 0 wet hours without a temperature (kept as rain)
00:10:12 rain: max 0 mm, mean 0 mm over 24 h; missing []
no rain data at all; refusing to run a dry storm
FAILED: w9
```

## tail inlets_2782517_35.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2782517_35.out
-rw-r--r-- 1 mgeldokla mgeldokla 3565 Dec 15 00:30 /home/mgeldokla/mass-flood-watch/inlets_2782517_35.out
$ tail -n 60 /home/mgeldokla/mass-flood-watch/inlets_2782517_35.out
code 7c1aee215f017f6c5fa49aff0446d9f59e77e59d in /home/mgeldokla/scratch/lisflood/code_7c1aee215f017f6c5fa49aff0446d9f59e77e59d
== task 35: open1_ev20230920_base (ev20230920, base) box 158000,907000,178000,927000 hours 48
BOX=158000,907000,178000,927000
HOURS=48
LF_CHAN_ENFORCE=1
LF_CN_AMC=II
LF_CN_SCALE=0.88
LF_INFIL_MMH=2
LF_LOSS=cn
LF_NOTCH_FIX=1
LF_PARITY=1
LF_PHASE=1
LF_QOUT=1
LF_VOUT=1
NAME=open1_ev20230920_base
RES=20
RESULTS_ROOT=open_base_v1
STORM=ev20230920
CPU build /home/mgeldokla/scratch/lisflood/build_cpu/lisflood
00:26:51 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
{'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}

real	3m55.495s
user	3m42.929s
sys	0m51.624s
00:26:51 w9 LISFLOOD-FP benchmark: ev20230920_proto_open1_ev20230920_base box (158000.0, 907000.0, 178000.0, 927000.0) res 20.0 m, 48 h from 2023-09-20T08:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
00:26:51 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
00:26:55 probe: {'quadrants': {'NW': 0.05369, 'NE': 0.00894, 'SW': 0.00894, 'SE': 0.00031}, 'flip_y': False, 'flip_x': False, 'scale': 1.0, 'probe_B_ratio': 1.0, 'convention': 'forward'}
00:26:55 elevation: 4 tiles of 10 m
00:26:56 edges (raw DEM at RES): N: nan 0, z 123.3..381.8, median 290.3, >1 m below inner 92 | S: nan 0, z 123.5..356.4, median 259.2, >1 m below inner 158 | W: nan 0, z 236.7..329.8, median 291.3, >1 m below inner 230 | E: nan 0, z 101.3..235.0, median 149.3, >1 m below inner 171
00:26:56 row 0 (north edge) every 20th cell: 301.6 318.2 312.2 341.7 336.8 345.5 355.4 352.4 375.3 362.6 367.2 360.8 362.5 352.3 341.6 322.3 312.3 285.9 327.4 282.2 259.9 251.2 272.8 302.2 305.7 299.6 323.5 327.0 291.4 284.1 265.7 223.4 236.4 277.3 263.0 265.4 308.3 290.4 224.9 221.6 243.1 227.1 197.5 178.2 228.5 190.7 142.8 124.8 132.7 152.8
00:26:56 row 1 every 20th cell: 302.1 316.0 312.2 341.5 336.3 345.8 355.4 352.0 374.1 362.6 367.4 359.4 360.8 354.6 341.7 322.5 312.6 286.5 323.8 281.8 261.8 250.2 272.4 301.3 305.9 300.0 322.8 328.4 292.2 282.5 265.7 222.1 234.9 276.6 263.4 265.5 307.7 289.5 224.8 219.6 242.4 226.8 196.6 178.2 228.6 192.1 142.7 124.7 132.0 151.9
00:26:56 grid 1000 x 1000 = 1.00 M cells at 20 m; sea 0.0%
00:26:56 NLCD impervious: 4/4 tiles, mean 9.4% paved
00:26:57 channels: 38,952 cells burnt, mean 0.13 m (volume-equivalent)
00:26:57 crossings: 523 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 128 notches joined to their outlet (253 cells)
00:26:59 LF_CHAN_ENFORCE=1: 6,153 of 40,648 channel cells lowered (mean 0.51 m, max 9.39 m, cap 10.0 m), 14 corner steps closed
00:27:00 depressions (4-connected): 17,179 cells carved (mean 0.26 m, max 3.93 m), 41 basins deeper than the cap kept, 2s
00:27:01 LF_LOSS=cn: AMC II, mean CN 63.8 (HSG A-D + NLCD impervious)
00:30:46 LF_PHASE: 0.0% of the precipitation frozen (max 0.0 mm water as snow), min 2 m temperature None C; 0 of 0 wet hours without a temperature (kept as rain)
00:30:46 rain: max 0 mm, mean 0 mm over 48 h; missing []
no rain data at all; refusing to run a dry storm
FAILED: w9
```

## tail inlets_2782517_40.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2782517_40.out
-rw-r--r-- 1 mgeldokla mgeldokla 3568 Dec 15 00:39 /home/mgeldokla/mass-flood-watch/inlets_2782517_40.out
$ tail -n 60 /home/mgeldokla/mass-flood-watch/inlets_2782517_40.out
code 7c1aee215f017f6c5fa49aff0446d9f59e77e59d in /home/mgeldokla/scratch/lisflood/code_7c1aee215f017f6c5fa49aff0446d9f59e77e59d
== task 40: open1_ev20240111_base (ev20240111, base) box 157000,867000,177000,887000 hours 41
BOX=157000,867000,177000,887000
HOURS=41
LF_CHAN_ENFORCE=1
LF_CN_AMC=II
LF_CN_SCALE=0.88
LF_INFIL_MMH=2
LF_LOSS=cn
LF_NOTCH_FIX=1
LF_PARITY=1
LF_PHASE=1
LF_QOUT=1
LF_VOUT=1
NAME=open1_ev20240111_base
RES=20
RESULTS_ROOT=open_base_v1
STORM=ev20240111
CPU build /home/mgeldokla/scratch/lisflood/build_cpu/lisflood
00:35:28 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
{'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}

real	3m32.471s
user	2m35.570s
sys	0m42.811s
00:35:30 w9 LISFLOOD-FP benchmark: ev20240111_proto_open1_ev20240111_base box (157000.0, 867000.0, 177000.0, 887000.0) res 20.0 m, 41 h from 2024-01-11T04:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
00:35:30 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
00:35:30 probe: {'quadrants': {'NW': 0.05369, 'NE': 0.00894, 'SW': 0.00894, 'SE': 0.00031}, 'flip_y': False, 'flip_x': False, 'scale': 1.0, 'probe_B_ratio': 1.0, 'convention': 'forward'}
00:35:31 elevation: 4 tiles of 10 m
00:35:32 edges (raw DEM at RES): N: nan 0, z 129.2..303.8, median 240.4, >1 m below inner 201 | S: nan 0, z 115.9..267.9, median 178.3, >1 m below inner 172 | W: nan 0, z 122.4..295.2, median 224.8, >1 m below inner 339 | E: nan 0, z 121.4..224.1, median 176.3, >1 m below inner 125
00:35:32 row 0 (north edge) every 20th cell: 217.9 192.5 196.9 216.3 235.7 256.2 252.6 261.5 282.1 295.5 284.6 282.4 286.0 294.7 285.5 292.0 269.5 269.4 274.3 285.6 287.3 249.7 273.9 281.6 265.1 250.1 241.4 257.6 239.8 254.7 253.1 228.1 204.1 180.8 170.5 165.3 184.8 176.3 148.5 151.5 153.2 145.5 151.9 197.4 208.8 202.3 147.9 129.2 135.4 164.6
00:35:32 row 1 every 20th cell: 213.8 192.9 196.4 214.8 234.8 254.5 251.8 260.4 282.2 295.0 285.5 283.8 285.0 297.3 286.4 291.7 269.9 269.4 274.1 283.4 287.0 250.0 273.8 281.8 265.7 250.1 240.9 256.7 237.7 256.6 255.2 229.9 206.9 183.3 173.0 164.9 181.0 178.4 144.9 151.1 154.1 147.2 152.4 196.7 208.0 204.7 148.6 129.3 134.3 164.1
00:35:32 grid 1000 x 1000 = 1.00 M cells at 20 m; sea 0.0%
00:35:32 NLCD impervious: 4/4 tiles, mean 7.6% paved
00:35:33 channels: 72,696 cells burnt, mean 0.09 m (volume-equivalent)
00:35:33 crossings: 1101 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 375 notches joined to their outlet (740 cells)
00:35:35 LF_CHAN_ENFORCE=1: 13,088 of 76,381 channel cells lowered (mean 0.55 m, max 9.92 m, cap 10.0 m), 37 corner steps closed
00:35:37 depressions (4-connected): 18,632 cells carved (mean 0.27 m, max 3.84 m), 36 basins deeper than the cap kept, 2s
00:35:37 LF_LOSS=cn: AMC II, mean CN 59.5 (HSG A-D + NLCD impervious)
00:39:01 LF_PHASE: 0.0% of the precipitation frozen (max 0.0 mm water as snow), min 2 m temperature None C; 0 of 0 wet hours without a temperature (kept as rain)
00:39:01 rain: max 0 mm, mean 0 mm over 41 h; missing []
no rain data at all; refusing to run a dry storm
FAILED: w9
```

## tail inlets_2782517_50.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2782517_50.out
-rw-r--r-- 1 mgeldokla mgeldokla 3568 Dec 15 01:08 /home/mgeldokla/mass-flood-watch/inlets_2782517_50.out
$ tail -n 60 /home/mgeldokla/mass-flood-watch/inlets_2782517_50.out
code 7c1aee215f017f6c5fa49aff0446d9f59e77e59d in /home/mgeldokla/scratch/lisflood/code_7c1aee215f017f6c5fa49aff0446d9f59e77e59d
== task 50: open1_ev20241219_base (ev20241219, base) box 157000,908000,177000,928000 hours 41
BOX=157000,908000,177000,928000
HOURS=41
LF_CHAN_ENFORCE=1
LF_CN_AMC=II
LF_CN_SCALE=0.88
LF_INFIL_MMH=2
LF_LOSS=cn
LF_NOTCH_FIX=1
LF_PARITY=1
LF_PHASE=1
LF_QOUT=1
LF_VOUT=1
NAME=open1_ev20241219_base
RES=20
RESULTS_ROOT=open_base_v1
STORM=ev20241219
CPU build /home/mgeldokla/scratch/lisflood/build_cpu/lisflood
01:05:26 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
{'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}

real	3m23.539s
user	2m35.516s
sys	0m44.001s
01:05:27 w9 LISFLOOD-FP benchmark: ev20241219_proto_open1_ev20241219_base box (157000.0, 908000.0, 177000.0, 928000.0) res 20.0 m, 41 h from 2024-12-19T12:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
01:05:27 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
01:05:27 probe: {'quadrants': {'NW': 0.05369, 'NE': 0.00894, 'SW': 0.00894, 'SE': 0.00031}, 'flip_y': False, 'flip_x': False, 'scale': 1.0, 'probe_B_ratio': 1.0, 'convention': 'forward'}
01:05:27 elevation: 4 tiles of 10 m
01:05:28 edges (raw DEM at RES): N: nan 0, z 149.1..385.0, median 300.3, >1 m below inner 131 | S: nan 0, z 126.8..369.2, median 260.0, >1 m below inner 136 | W: nan 0, z 235.6..368.0, median 290.8, >1 m below inner 157 | E: nan 0, z 109.4..240.4, median 182.0, >1 m below inner 305
01:05:28 row 0 (north edge) every 20th cell: 297.4 336.1 305.6 312.6 322.5 319.0 326.8 353.9 343.8 379.6 344.5 352.3 355.0 364.5 366.2 353.4 340.6 322.4 308.3 285.4 291.1 260.3 250.7 257.1 271.0 294.4 315.1 324.5 321.5 322.1 300.6 284.5 247.2 235.1 275.3 276.7 266.7 305.5 304.0 302.8 279.1 250.1 283.8 256.5 250.5 188.2 159.5 178.1 173.9 151.1
01:05:28 row 1 every 20th cell: 298.0 338.0 305.8 312.4 322.4 319.5 328.1 355.4 344.5 380.5 344.5 351.8 356.7 363.8 366.2 353.5 340.8 323.1 306.6 285.0 291.9 262.2 250.7 256.8 271.1 294.5 315.4 324.5 320.6 321.7 300.0 285.2 245.1 234.6 272.3 276.3 266.8 305.3 302.1 302.0 280.0 248.6 283.1 254.7 253.3 187.7 159.9 174.8 172.8 151.3
01:05:28 grid 1000 x 1000 = 1.00 M cells at 20 m; sea 0.0%
01:05:28 NLCD impervious: 4/4 tiles, mean 9.5% paved
01:05:29 channels: 39,360 cells burnt, mean 0.12 m (volume-equivalent)
01:05:29 crossings: 500 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 120 notches joined to their outlet (238 cells)
01:05:31 LF_CHAN_ENFORCE=1: 6,331 of 40,964 channel cells lowered (mean 0.49 m, max 9.39 m, cap 10.0 m), 13 corner steps closed
01:05:33 depressions (4-connected): 17,097 cells carved (mean 0.26 m, max 3.93 m), 34 basins deeper than the cap kept, 2s
01:05:33 LF_LOSS=cn: AMC II, mean CN 64.1 (HSG A-D + NLCD impervious)
01:08:50 LF_PHASE: 100.0% of the precipitation frozen (max 2.5 mm water as snow), min 2 m temperature -6.0 C; 0 of 7 wet hours without a temperature (kept as rain)
01:08:50 rain: max 0 mm, mean 0 mm over 41 h; missing []
no rain data at all; refusing to run a dry storm
FAILED: w9
```

## tail inlets_2782517_62.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2782517_62.out
-rw-r--r-- 1 mgeldokla mgeldokla 3573 Dec 15 01:42 /home/mgeldokla/mass-flood-watch/inlets_2782517_62.out
$ tail -n 60 /home/mgeldokla/mass-flood-watch/inlets_2782517_62.out
code 7c1aee215f017f6c5fa49aff0446d9f59e77e59d in /home/mgeldokla/scratch/lisflood/code_7c1aee215f017f6c5fa49aff0446d9f59e77e59d
== task 62: open1_ev20260224_base (ev20260224, base) box 159000,876000,179000,896000 hours 40
BOX=159000,876000,179000,896000
HOURS=40
LF_CHAN_ENFORCE=1
LF_CN_AMC=II
LF_CN_SCALE=0.88
LF_INFIL_MMH=2
LF_LOSS=cn
LF_NOTCH_FIX=1
LF_PARITY=1
LF_PHASE=1
LF_QOUT=1
LF_VOUT=1
NAME=open1_ev20260224_base
RES=20
RESULTS_ROOT=open_base_v1
STORM=ev20260224
CPU build /home/mgeldokla/scratch/lisflood/build_cpu/lisflood
01:37:51 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
{'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}

real	4m19.963s
user	16m14.408s
sys	0m40.295s
01:37:51 w9 LISFLOOD-FP benchmark: ev20260224_proto_open1_ev20260224_base box (159000.0, 876000.0, 179000.0, 896000.0) res 20.0 m, 40 h from 2026-02-24T12:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
01:37:51 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
01:39:01 probe: {'quadrants': {'NW': 0.05369, 'NE': 0.00894, 'SW': 0.00894, 'SE': 0.00031}, 'flip_y': False, 'flip_x': False, 'scale': 1.0, 'probe_B_ratio': 1.0, 'convention': 'forward'}
01:39:02 elevation: 4 tiles of 10 m
01:39:02 edges (raw DEM at RES): N: nan 0, z 140.0..387.7, median 268.6, >1 m below inner 146 | S: nan 0, z 143.3..301.8, median 206.9, >1 m below inner 143 | W: nan 0, z 189.7..270.0, median 230.4, >1 m below inner 456 | E: nan 0, z 107.5..229.5, median 126.5, >1 m below inner 226
01:39:02 row 0 (north edge) every 20th cell: 227.4 270.4 270.4 307.2 298.9 268.9 267.2 287.9 307.0 304.4 343.1 316.8 316.9 335.9 333.3 362.9 362.5 341.4 342.6 386.1 369.8 353.5 300.5 290.1 228.2 272.7 320.3 320.1 314.7 254.2 254.3 235.9 229.1 246.8 241.5 212.7 195.4 195.8 213.2 185.1 174.5 178.1 201.1 215.0 196.9 153.8 155.0 156.1 180.1 148.2
01:39:02 row 1 every 20th cell: 227.4 270.8 269.1 306.1 297.4 268.1 266.0 285.1 304.0 304.4 342.3 316.8 317.1 335.5 333.4 362.6 362.1 341.7 343.6 387.7 369.4 352.7 302.8 292.4 228.2 266.9 319.5 321.7 313.7 254.8 254.8 235.9 226.3 247.1 242.7 214.2 191.7 194.5 213.2 184.7 172.6 178.0 201.2 214.8 197.1 153.8 153.1 154.0 178.6 147.2
01:39:02 grid 1000 x 1000 = 1.00 M cells at 20 m; sea 0.0%
01:39:02 NLCD impervious: 4/4 tiles, mean 14.2% paved
01:39:03 channels: 64,357 cells burnt, mean 0.08 m (volume-equivalent)
01:39:03 crossings: 1117 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 390 notches joined to their outlet (764 cells)
01:39:05 LF_CHAN_ENFORCE=1: 11,642 of 67,796 channel cells lowered (mean 0.69 m, max 9.92 m, cap 10.0 m), 34 corner steps closed
01:39:06 depressions (4-connected): 18,233 cells carved (mean 0.32 m, max 3.96 m), 95 basins deeper than the cap kept, 1s
01:39:07 LF_LOSS=cn: AMC II, mean CN 64.3 (HSG A-D + NLCD impervious)
01:42:11 LF_PHASE: 100.0% of the precipitation frozen (max 4.6 mm water as snow), min 2 m temperature -12.0 C; 0 of 5 wet hours without a temperature (kept as rain)
01:42:11 rain: max 0 mm, mean 0 mm over 40 h; missing []
no rain data at all; refusing to run a dry storm
FAILED: w9
```

## tail inlets_2782517_70.out

```
$ ls -la /home/mgeldokla/mass-flood-watch/inlets_2782517_70.out
-rw-r--r-- 1 mgeldokla mgeldokla 3568 Dec 15 01:53 /home/mgeldokla/mass-flood-watch/inlets_2782517_70.out
$ tail -n 60 /home/mgeldokla/mass-flood-watch/inlets_2782517_70.out
code 7c1aee215f017f6c5fa49aff0446d9f59e77e59d in /home/mgeldokla/scratch/lisflood/code_7c1aee215f017f6c5fa49aff0446d9f59e77e59d
== task 70: open1_ev20260809_base (ev20260809, base) box 157000,871000,177000,891000 hours 48
BOX=157000,871000,177000,891000
HOURS=48
LF_CHAN_ENFORCE=1
LF_CN_AMC=II
LF_CN_SCALE=0.88
LF_INFIL_MMH=2
LF_LOSS=cn
LF_NOTCH_FIX=1
LF_PARITY=1
LF_PHASE=1
LF_QOUT=1
LF_VOUT=1
NAME=open1_ev20260809_base
RES=20
RESULTS_ROOT=open_base_v1
STORM=ev20260809
CPU build /home/mgeldokla/scratch/lisflood/build_cpu/lisflood
01:50:05 sink probe: {'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}
{'volume_ratio': 1.0, 'west_minus_east_m': 0.0505, 'expect_west_m': 0.06, 'mass_last': '600.000      5.0000     5.0000     120         640000.0000   44800.0000  0.000       0.000      0.000             0.0000       0.0000  -19200.0000'}

real	3m51.661s
user	3m8.116s
sys	0m48.444s
01:50:06 w9 LISFLOOD-FP benchmark: ev20260809_proto_open1_ev20260809_base box (157000.0, 871000.0, 177000.0, 891000.0) res 20.0 m, 48 h from 2026-08-09T04:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
01:50:06 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
01:50:07 probe: {'quadrants': {'NW': 0.05369, 'NE': 0.00894, 'SW': 0.00894, 'SE': 0.00031}, 'flip_y': False, 'flip_x': False, 'scale': 1.0, 'probe_B_ratio': 1.0, 'convention': 'forward'}
01:50:07 elevation: 4 tiles of 10 m
01:50:08 edges (raw DEM at RES): N: nan 0, z 142.1..336.5, median 258.0, >1 m below inner 211 | S: nan 0, z 137.0..261.3, median 205.8, >1 m below inner 228 | W: nan 0, z 143.3..295.2, median 234.3, >1 m below inner 368 | E: nan 0, z 121.4..224.1, median 168.4, >1 m below inner 158
01:50:08 row 0 (north edge) every 20th cell: 257.9 253.6 234.2 200.5 229.3 229.3 245.0 242.2 260.3 276.9 270.6 262.2 290.7 273.0 286.6 326.8 320.5 335.3 309.8 307.3 309.8 313.6 322.5 332.3 325.7 300.5 285.6 293.0 269.9 290.7 303.4 302.1 266.4 243.2 188.2 166.4 170.0 175.6 193.9 173.6 157.1 173.2 153.3 149.9 151.1 166.5 142.1 157.1 191.0 171.9
01:50:08 row 1 every 20th cell: 257.1 251.5 233.4 200.4 230.4 229.7 244.2 241.4 261.0 277.3 270.6 260.6 291.8 274.9 285.9 326.0 321.7 337.8 310.5 307.3 309.3 313.4 323.0 330.8 325.9 298.8 284.4 296.6 270.5 285.8 302.0 301.9 269.3 246.2 188.0 166.4 169.9 175.7 191.5 172.8 157.0 178.1 153.6 150.0 151.1 168.4 142.0 155.6 186.0 167.5
01:50:08 grid 1000 x 1000 = 1.00 M cells at 20 m; sea 0.0%
01:50:08 NLCD impervious: 4/4 tiles, mean 10.3% paved
01:50:09 channels: 69,187 cells burnt, mean 0.09 m (volume-equivalent)
01:50:09 crossings: 1138 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 389 notches joined to their outlet (763 cells)
01:50:11 LF_CHAN_ENFORCE=1: 12,941 of 72,875 channel cells lowered (mean 0.63 m, max 9.92 m, cap 10.0 m), 38 corner steps closed
01:50:13 depressions (4-connected): 19,001 cells carved (mean 0.28 m, max 3.84 m), 36 basins deeper than the cap kept, 2s
01:50:13 LF_LOSS=cn: AMC II, mean CN 61.3 (HSG A-D + NLCD impervious)
01:53:57 LF_PHASE: 0.0% of the precipitation frozen (max 0.0 mm water as snow), min 2 m temperature None C; 0 of 0 wet hours without a temperature (kept as rain)
01:53:57 rain: max 0 mm, mean 0 mm over 48 h; missing []
no rain data at all; refusing to run a dry storm
FAILED: w9
```
