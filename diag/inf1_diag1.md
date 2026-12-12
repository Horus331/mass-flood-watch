# Turing diagnostics: inf1_diag1

2026-12-12T22:52:39Z on compute-2-08.int.turing.wpi.edu, job 2777826, repo b7878cb0bb

## disk and quota

```
$ df -h /home/mgeldokla /home/mgeldokla/scratch /home/mgeldokla/scratch/lisflood
Filesystem                                                                                                                                                        Size  Used Avail Use% Mounted on
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/home/1c0b431a-0173-438f-85b5-1dfe3ac805cc     1.8P  1.2P  606T  67% /home
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  606T  67% /scratch
10.128.144.101:6789,10.128.144.102:6789,10.128.144.103:6789,10.128.144.104:6789,10.128.144.105:6789:/volumes/turing/scratch/b64517ac-7392-486c-abd8-53a3a064990c  1.8P  1.2P  606T  67% /scratch
$ readlink -f /home/mgeldokla/scratch
/scratch/mgeldokla
$ quota -s
timeout: failed to run command 'quota': Permission denied
$ bash -c du -sh /home/mgeldokla/scratch/lisflood/* 2>/dev/null | sort -h | tail -n 50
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
25G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m7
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
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m5
40G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m6
41G	/home/mgeldokla/scratch/lisflood/inlets_v1
41G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026120600_m0
41G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m0
41G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m1
41G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m2
41G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m3
41G	/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m4
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_any
73G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_site_d3_sep2023_t2
195G	/home/mgeldokla/scratch/lisflood/run_sep2023_proto_probe_d3_10m_sep2023
$ du -sh /home/mgeldokla/scratch/lisflood
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m6/results/res-0571.elev': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m6/results/res-0570.elev.gz.tmp': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m6/results/res-0575.Qy': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m6/results/res-0576.wd': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m6/results/res-0570.elev': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m6/results/res-0571.elev.gz.tmp': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m6/results/res-0572.elev.gz.tmp': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m6/results/res-0576.Qx': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m6/results/res-0573.Qy': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m6/results/res-0574.Qx': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m6/results/res-0575.wd': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m6/results/res-0574.Qy': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m6/results/res-0575.Qx': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m6/results/res-0576.Qy': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m6/results/res-0574.wd': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m6/results/res-0573.Qx': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m7/results/res-0308.Qx': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m7/results/res-0309.Qy': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m7/results/res-0310.wd': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m7/results/res-0309.wd': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m7/results/res-0309.Qx': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m7/results/res-0310.Qy': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m7/results/res-0310.Qx': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m5/results/res-0573.wd': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m5/results/res-0573.elev': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m5/results/res-0575.Qy': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m5/results/res-0576.wd': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m5/results/res-0572.Qx': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m5/results/res-0575.elev': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m5/results/res-0576.Qx': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m5/results/res-0574.elev': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m5/results/res-0573.Qy': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m5/results/res-0574.Qx': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m5/results/res-0575.wd': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m5/results/res-0574.Qy': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m5/results/res-0575.Qx': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m5/results/res-0576.Qy': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m5/results/res-0574.wd': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m5/results/res-0576.elev': No such file or directory
du: cannot access '/home/mgeldokla/scratch/lisflood/run_forecast_fcd3_forecast_d3_2026121218_m5/results/res-0573.Qx': No such file or directory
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
short* up 1-00:00:00 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
short* up 1-00:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
short* up 1-00:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
short* up 1-00:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
short* up 1-00:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
short* up 1-00:00:00 30 (null) 64+ 512000+
short* up 1-00:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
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
quick up 12:00:00 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
quick up 12:00:00 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
quick up 12:00:00 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
quick up 12:00:00 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
quick up 12:00:00 30 (null) 64+ 512000+
quick up 12:00:00 1 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 96 1024000
quick up 12:00:00 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
quick up 12:00:00 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
research up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
research up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
research up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
research up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
research up infinite 12 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96 512000
research up infinite 20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 96 512000
research up infinite 24 (null) 64+ 512000+
scavenger up infinite 4 gpu:A100:4,gpumem:no_consume:80G 64 512000
scavenger up infinite 1 gpu:H100:4(S:0-1),gpumem:no_consume:80G 128 512000
scavenger up infinite 2 gpu:H200:8(S:0-1),gpumem:no_consume:141G 128 1536000
scavenger up infinite 1 gpu:A100:2(S:0-1),gpumem:no_consume:40G 112 512000
scavenger up infinite 1 gpu:V100:10(S:0-1),gpumem:no_consume:32G 80 384000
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
2777495_0 q_inf1_base long RUNNING 1:33:40 8:00:00 compute-3-01 N/A
2777496_25 q_inf1_smoke long RUNNING 1:33:40 8:00:00 compute-3-06 N/A
2777496_26 q_inf1_smoke long RUNNING 1:33:40 8:00:00 compute-3-06 N/A
2777034_7 q_fcd3_forecast_d3_2026121218_post short PENDING 0:00 8:00:00 (Dependency) N/A
2777497 q_inf1_smoke_collect short PENDING 0:00 1:00:00 (Dependency) N/A
2777824 flood_queue short PENDING 0:00 20:00 (BeginTime) N/A
2777034_5 q_fcd3_forecast_d3_2026121218_post short RUNNING 0:02 8:00:00 compute-2-03 N/A
2777034_6 q_fcd3_forecast_d3_2026121218_post short RUNNING 0:02 8:00:00 compute-4-05 N/A
2777034_4 q_fcd3_forecast_d3_2026121218_post short RUNNING 6:36 8:00:00 compute-3-01 N/A
2777034_0 q_fcd3_forecast_d3_2026121218_post short RUNNING 19:41 8:00:00 compute-2-03 N/A
2777034_1 q_fcd3_forecast_d3_2026121218_post short RUNNING 20:12 8:00:00 compute-2-06 N/A
2777034_2 q_fcd3_forecast_d3_2026121218_post short RUNNING 20:12 8:00:00 compute-3-01 N/A
2777034_3 q_fcd3_forecast_d3_2026121218_post short RUNNING 20:12 8:00:00 compute-3-01 N/A
2777033_7 q_fcd3_forecast_d3_2026121218 short RUNNING 20:12 3:00:00 gpu-5-11 gres/gpu:1
2777826 q_inf1_diag1 short RUNNING 3:04 30:00 compute-2-08 N/A
array tasks expanded: 15, job records: 15
```

## GPU queue position (short / quick)

```
$ sprio -u mgeldokla
          JOBID PARTITION     USER   PRIORITY       SITE        AGE  FAIRSHARE    JOBSIZE  PARTITION
        2777034 short     mgeldokl      61904          0        899      60000          6       1000
        2777497 short     mgeldokl      61455          0        450      60000          5       1000
        2777824 short     mgeldokl      61006          0          2      60000          5       1000
      1 whitehill-0-02 A100 gpu:A100:2(S:0-1),gpumem:no_consume:40G down*
      2 gpu-4-12 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G allocated
      1 gpu-4-14 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G down*
      1 gpu-4-11 A100,EPYC-7543,A100-80G gpu:A100:4,gpumem:no_consume:80G mixed-
      7 aswin-02 EPYC-7543 (null) reserved
      4 compute-2-01 EPYC-7543,AMD (null) allocated
      3 compute-2-05 EPYC-7543,AMD (null) mixed
      1 compute-2-02 EPYC-7543,AMD (null) mixed-
      1 compute-3-02 EPYC-9654,AMD (null) allocated
      7 compute-3-01 EPYC-9654,AMD (null) mixed
      1 gpu-5-11 H100 gpu:H100:4(S:0-1),gpumem:no_consume:80G mixed-
      2 gpu-5-31 H200 gpu:H200:8(S:0-1),gpumem:no_consume:141G mixed-
      2 compute-4-03 Intel,6767P (null) allocated
      5 compute-4-01 Intel,6767P (null) mixed
      1 murai-01 L40S gpu:L40S:2(S:0-1),gpumem:no_consume:48G reserved
      1 gpu-5-25 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G allocated
      1 gpu-5-24 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G drained
     10 gpu-5-21 L40S gpu:L40S:4(S:0-1),gpumem:no_consume:48G mixed
      1 gpu-6-17 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G drained
      1 gpu-6-13 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G idle
     18 gpu-6-01 RTX6000B,Intel gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G mixed
      1 gpu-3-01 V100 gpu:V100:10(S:0-1),gpumem:no_consume:32G drained
      1 $ sinfo -N -p short -o %N %f %G %T --noheader
$ squeue -p short -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2413510 ttjokro 173736 N/A DependencyNeverSatisfied
2589697 zhuang5 158206 N/A Dependency
2210407 zhuang5 158206 N/A DependencyNeverSatisfied
2210346 zhuang5 158206 N/A DependencyNeverSatisfied
2422034 bluitel 145384 N/A DependencyNeverSatisfied
2684774 vajagadeesh 121306 N/A DependencyNeverSatisfied
2691966 vajagadeesh 114739 N/A DependencyNeverSatisfied
2692331 vajagadeesh 114499 N/A DependencyNeverSatisfied
2694798 vajagadeesh 112830 N/A DependencyNeverSatisfied
2426714 aakarande 107227 N/A DependencyNeverSatisfied
2426715 aakarande 107225 N/A Dependency
2426647 aakarande 107225 N/A DependencyNeverSatisfied
2618870 oiguest 86938 gres/gpu:1 Dependency
2618869 oiguest 86938 gres/gpu:1 Dependency
2618868 oiguest 86938 gres/gpu:1 Dependency
2618867 oiguest 86938 gres/gpu:1 Dependency
2618866 oiguest 86938 gres/gpu:1 DependencyNeverSatisfied
2768830 mttimko 84050 N/A Dependency
2768829 mttimko 84050 N/A DependencyNeverSatisfied
2768827 mttimko 84050 N/A Dependency
2768826 mttimko 84050 N/A DependencyNeverSatisfied
2768825_[1-54%28] mttimko 84049 N/A DependencyNeverSatisfied
2768835 mttimko 84047 N/A DependencyNeverSatisfied
2768833 mttimko 84047 N/A DependencyNeverSatisfied
2768831 mttimko 84047 N/A DependencyNeverSatisfied
2768828 mttimko 84047 N/A DependencyNeverSatisfied
2725681_[0-19] adfield 83237 gres/gpu:A100:1 DependencyNeverSatisfied
2725682 adfield 83237 N/A DependencyNeverSatisfied
2735815_5 egsmith 67159 gres/gpu:1 Dependency
2735815_4 egsmith 67159 gres/gpu:1 Dependency
2735815_3 egsmith 67159 gres/gpu:1 Dependency
2735815_2 egsmith 67159 gres/gpu:1 Dependency
2735815_1 egsmith 67159 gres/gpu:1 Dependency
2735815_0 egsmith 67159 gres/gpu:1 Dependency
2735814_[0-5%2] egsmith 67159 gres/gpu:1 Dependency
2735813_[0-5%6] egsmith 67159 gres/gpu:1 Dependency
2735812_[0-5%6] egsmith 67159 gres/gpu:1 Dependency
2777034_7 mgeldokla 61904 N/A Dependency
2777625 mataeikachooei 61713 gres/gpu:1 Priority
2777624 mataeikachooei 61713 gres/gpu:1 Priority
2777623 mataeikachooei 61713 gres/gpu:1 Priority
2777722 mataeikachooei 61713 gres/gpu:1 Priority
2777721 mataeikachooei 61713 gres/gpu:1 Priority
2777720 mataeikachooei 61713 gres/gpu:1 Priority
2777719 mataeikachooei 61713 gres/gpu:1 Priority
2777718 mataeikachooei 61713 gres/gpu:1 Priority
2777717 mataeikachooei 61713 gres/gpu:1 Priority
2777716 mataeikachooei 61713 gres/gpu:1 Priority
2777715 mataeikachooei 61713 gres/gpu:1 Priority
2777714 mataeikachooei 61713 gres/gpu:1 Priority
2777713 mataeikachooei 61713 gres/gpu:1 Priority
2777712 mataeikachooei 61713 gres/gpu:1 Priority
2777711 mataeikachooei 61713 gres/gpu:1 Priority
2777710 mataeikachooei 61713 gres/gpu:1 Priority
2777709 mataeikachooei 61713 gres/gpu:1 Priority
2777708 mataeikachooei 61713 gres/gpu:1 Priority
2777707 mataeikachooei 61713 gres/gpu:1 Priority
2777706 mataeikachooei 61713 gres/gpu:1 Priority
2777705 mataeikachooei 61713 gres/gpu:1 Priority
$ squeue -p quick -t PD --sort=-p -o %i %u %Q %b %r
JOBID USER PRIORITY TRES_PER_NODE REASON
2768836 mttimko 93046 N/A Dependency
2755315 egsmith 69225 gres/gpu:V100:1 ReqNodeNotAvail, UnavailableNodes:gpu-4-14,whitehill-0-02
2734654 qli7 34168 gres/gpu:H200:1 Nodes required for job are DOWN, DRAINED or reserved for jobs in higher priority partitions
2774556 kle6 22641 gres/gpu:1 Dependency
2774953 kle6 21386 N/A Dependency
2777019 dsingh1 14872 gres/gpu:1,gres/gpumem:44G Dependency
2776548 qli7 13717 gres/gpu:H200:1 Priority
2776547 qli7 13716 gres/gpu:H200:1 Priority
2776546 qli7 13715 gres/gpu:H200:1 Priority
2751495 dsingh1 10155 N/A Dependency
2751494_[10-11] dsingh1 1155 gres/gpu:1,gres/gpumem:24G QOSMaxGRESPerUser
$ bash -c squeue -p short -t R -h -o '%b %N' | sort | uniq -c | sort -rn | head -30
     17 N/A compute-3-02
     16 N/A compute-4-08
     16 N/A compute-4-06
     16 N/A compute-3-04
     12 N/A compute-3-03
     11 N/A compute-4-05
     11 N/A compute-2-08
     10 N/A compute-4-02
      8 N/A compute-2-05
      8 N/A compute-2-04
      8 N/A compute-2-03
      8 N/A compute-2-02
      7 gres/gpu:H200:1 gpu-5-32
      7 N/A compute-3-06
      7 N/A compute-2-06
      7 N/A compute-2-01
      6 N/A compute-3-01
      6 N/A compute-2-07
      5 N/A compute-3-07
      5 N/A compute-3-05
      4 gres/gpu:H200:1 gpu-5-31
      3 gres/gpu:1 gpu-5-41
      3 gres/gpu:1 gpu-5-28
      3 gres/gpu:1 gpu-5-27
      3 gres/gpu:1 gpu-5-25
      3 N/A compute-3-08
      2 gres/gpu:A100:1 gpu-4-15
      2 gres/gpu:A100:1 gpu-4-12
      2 gres/gpu:1,gres/gpumem:44G gpu-5-23
      2 gres/gpu:1 gpu-6-16
$ sinfo -p short -N -o %N %G %C %T --noheader
aswin-02 (null) 0/64/0/64 reserved
aswin-03 (null) 0/64/0/64 reserved
aswin-04 (null) 0/64/0/64 reserved
aswin-05 (null) 0/64/0/64 reserved
aswin-06 (null) 0/64/0/64 reserved
aswin-07 (null) 0/64/0/64 reserved
aswin-08 (null) 0/64/0/64 reserved
compute-2-01 (null) 64/0/0/64 allocated
compute-2-02 (null) 62/2/0/64 mixed-
compute-2-03 (null) 64/0/0/64 allocated
compute-2-04 (null) 64/0/0/64 allocated
compute-2-05 (null) 60/4/0/64 mixed
compute-2-06 (null) 56/8/0/64 mixed
compute-2-07 (null) 64/0/0/64 allocated
compute-2-08 (null) 63/1/0/64 mixed
compute-3-01 (null) 186/6/0/192 mixed
compute-3-02 (null) 192/0/0/192 allocated
compute-3-03 (null) 188/4/0/192 mixed
compute-3-04 (null) 128/64/0/192 mixed
compute-3-05 (null) 176/16/0/192 mixed
compute-3-06 (null) 180/12/0/192 mixed
compute-3-07 (null) 180/12/0/192 mixed
compute-3-08 (null) 166/26/0/192 mixed
compute-4-01 (null) 96/32/0/128 mixed
compute-4-02 (null) 48/80/0/128 mixed
compute-4-03 (null) 128/0/0/128 allocated
compute-4-05 (null) 88/40/0/128 mixed
compute-4-06 (null) 123/5/0/128 mixed
compute-4-07 (null) 128/0/0/128 allocated
compute-4-08 (null) 126/2/0/128 mixed
gpu-3-01 gpu:V100:10(S:0-1),gpumem:no_consume:32G 0/0/80/80 drained
gpu-4-11 gpu:A100:4,gpumem:no_consume:80G 57/7/0/64 mixed-
gpu-4-12 gpu:A100:4,gpumem:no_consume:80G 64/0/0/64 allocated
gpu-4-14 gpu:A100:4,gpumem:no_consume:80G 0/0/64/64 down*
gpu-4-15 gpu:A100:4,gpumem:no_consume:80G 64/0/0/64 allocated
gpu-5-11 gpu:H100:4(S:0-1),gpumem:no_consume:80G 24/104/0/128 mixed-
gpu-5-21 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 34/62/0/96 mixed
gpu-5-22 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 34/62/0/96 mixed
gpu-5-23 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 72/24/0/96 mixed
gpu-5-24 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 0/0/96/96 drained
gpu-5-25 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 96/0/0/96 allocated
gpu-5-26 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 78/18/0/96 mixed
gpu-5-27 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 64/32/0/96 mixed
gpu-5-28 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 34/62/0/96 mixed
gpu-5-31 gpu:H200:8(S:0-1),gpumem:no_consume:141G 36/92/0/128 mixed-
gpu-5-32 gpu:H200:8(S:0-1),gpumem:no_consume:141G 48/80/0/128 mixed-
gpu-5-41 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 24/72/0/96 mixed
gpu-5-42 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 68/28/0/96 mixed
gpu-5-43 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 38/58/0/96 mixed
gpu-5-44 gpu:L40S:4(S:0-1),gpumem:no_consume:48G 20/76/0/96 mixed
gpu-6-01 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed
gpu-6-02 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 84/12/0/96 mixed
gpu-6-03 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 24/72/0/96 mixed
gpu-6-04 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed
gpu-6-05 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-06 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 18/78/0/96 mixed
gpu-6-07 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed
gpu-6-08 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 10/86/0/96 mixed
gpu-6-09 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed
gpu-6-10 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed
gpu-6-11 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 8/88/0/96 mixed
gpu-6-12 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 16/80/0/96 mixed
gpu-6-13 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/96/0/96 idle
gpu-6-14 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 4/92/0/96 mixed
gpu-6-15 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 12/84/0/96 mixed
gpu-6-16 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 24/72/0/96 mixed
gpu-6-17 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 0/0/96/96 drained
gpu-6-18 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed
gpu-6-19 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 20/76/0/96 mixed
gpu-6-20 gpu:rtx_pro_6000_b:2(S:0-1),gpumem:no_consume:96G 4/92/0/96 mixed
murai-01 gpu:L40S:2(S:0-1),gpumem:no_consume:48G 0/96/0/96 reserved
whitehill-0-02 gpu:A100:2(S:0-1),gpumem:no_consume:40G 0/0/112/112 down*
```

## sacct 2777496,2777495

```
$ sacct -P -j 2777496,2777495 --format=JobID,JobName%30,Partition,State,ExitCode,Submit,Start,End,Elapsed,MaxRSS,ReqMem,AllocTRES%60,NodeList
JobID|JobName|Partition|State|ExitCode|Submit|Start|End|Elapsed|MaxRSS|ReqMem|AllocTRES|NodeList
2777495_0|q_inf1_base|long|RUNNING|0:0|2026-12-12T21:21:43|2026-12-12T21:21:59|Unknown|01:33:40||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-01
2777495_0.batch|batch||RUNNING|0:0|2026-12-12T21:21:59|2026-12-12T21:21:59|Unknown|01:33:40|||cpu=16,mem=64G,node=1|compute-3-01
2777495_1|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:21:59|2026-12-12T21:35:12|00:13:13||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-01
2777495_1.batch|batch||COMPLETED|0:0|2026-12-12T21:21:59|2026-12-12T21:21:59|2026-12-12T21:35:12|00:13:13|2500388K||cpu=16,mem=64G,node=1|compute-3-01
2777495_2|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:21:59|2026-12-12T21:36:29|00:14:30||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-02
2777495_2.batch|batch||COMPLETED|0:0|2026-12-12T21:21:59|2026-12-12T21:21:59|2026-12-12T21:36:29|00:14:30|2492992K||cpu=16,mem=64G,node=1|compute-4-02
2777495_3|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:21:59|2026-12-12T21:35:39|00:13:40||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-02
2777495_3.batch|batch||COMPLETED|0:0|2026-12-12T21:21:59|2026-12-12T21:21:59|2026-12-12T21:35:39|00:13:40|2493872K||cpu=16,mem=64G,node=1|compute-4-02
2777495_4|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:21:59|2026-12-12T21:32:07|00:10:08||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-02
2777495_4.batch|batch||COMPLETED|0:0|2026-12-12T21:21:59|2026-12-12T21:21:59|2026-12-12T21:32:07|00:10:08|6642716K||cpu=16,mem=64G,node=1|compute-4-02
2777495_5|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:21:59|2026-12-12T21:33:49|00:11:50||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2777495_5.batch|batch||COMPLETED|0:0|2026-12-12T21:21:59|2026-12-12T21:21:59|2026-12-12T21:33:49|00:11:50|2529736K||cpu=16,mem=64G,node=1|compute-3-05
2777495_6|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:21:59|2026-12-12T21:33:32|00:11:33||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2777495_6.batch|batch||COMPLETED|0:0|2026-12-12T21:21:59|2026-12-12T21:21:59|2026-12-12T21:33:32|00:11:33|2515164K||cpu=16,mem=64G,node=1|compute-3-05
2777495_7|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:21:59|2026-12-12T21:46:39|00:24:40||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-04
2777495_7.batch|batch||COMPLETED|0:0|2026-12-12T21:21:59|2026-12-12T21:21:59|2026-12-12T21:46:39|00:24:40|3103620K||cpu=16,mem=64G,node=1|compute-3-04
2777495_8|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:21:59|2026-12-12T21:38:57|00:16:58||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-04
2777495_8.batch|batch||COMPLETED|0:0|2026-12-12T21:21:59|2026-12-12T21:21:59|2026-12-12T21:38:57|00:16:58|2514156K||cpu=16,mem=64G,node=1|compute-3-04
2777495_9|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:21:59|2026-12-12T21:44:24|00:22:25||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-04
2777495_9.batch|batch||COMPLETED|0:0|2026-12-12T21:21:59|2026-12-12T21:21:59|2026-12-12T21:44:24|00:22:25|2476524K||cpu=16,mem=64G,node=1|compute-3-04
2777495_10|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:21:59|2026-12-12T21:42:20|00:20:21||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-04
2777495_10.batch|batch||COMPLETED|0:0|2026-12-12T21:21:59|2026-12-12T21:21:59|2026-12-12T21:42:20|00:20:21|2934688K||cpu=16,mem=64G,node=1|compute-3-04
2777495_11|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:21:59|2026-12-12T21:34:45|00:12:46||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-06
2777495_11.batch|batch||COMPLETED|0:0|2026-12-12T21:21:59|2026-12-12T21:21:59|2026-12-12T21:34:45|00:12:46|2519292K||cpu=16,mem=64G,node=1|compute-3-06
2777495_12|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:32:33|2026-12-12T21:46:28|00:13:55||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-06
2777495_12.batch|batch||COMPLETED|0:0|2026-12-12T21:32:33|2026-12-12T21:32:33|2026-12-12T21:46:28|00:13:55|2551488K||cpu=16,mem=64G,node=1|compute-3-06
2777495_13|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:33:33|2026-12-12T21:43:47|00:10:14||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2777495_13.batch|batch||COMPLETED|0:0|2026-12-12T21:33:33|2026-12-12T21:33:33|2026-12-12T21:43:47|00:10:14|2485608K||cpu=16,mem=64G,node=1|compute-3-05
2777495_14|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:34:03|2026-12-12T21:41:56|00:07:53||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2777495_14.batch|batch||COMPLETED|0:0|2026-12-12T21:34:03|2026-12-12T21:34:03|2026-12-12T21:41:56|00:07:53|2470232K||cpu=16,mem=64G,node=1|compute-3-05
2777495_15|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:35:04|2026-12-12T21:45:42|00:10:38||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-06
2777495_15.batch|batch||COMPLETED|0:0|2026-12-12T21:35:04|2026-12-12T21:35:04|2026-12-12T21:45:42|00:10:38|2521612K||cpu=16,mem=64G,node=1|compute-3-06
2777495_16|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:35:34|2026-12-12T21:44:56|00:09:22||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-01
2777495_16.batch|batch||COMPLETED|0:0|2026-12-12T21:35:34|2026-12-12T21:35:34|2026-12-12T21:44:56|00:09:22|2547220K||cpu=16,mem=64G,node=1|compute-3-01
2777495_17|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:36:04|2026-12-12T21:44:46|00:08:42||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-01
2777495_17.batch|batch||COMPLETED|0:0|2026-12-12T21:36:04|2026-12-12T21:36:04|2026-12-12T21:44:46|00:08:42|2487024K||cpu=16,mem=64G,node=1|compute-3-01
2777495_18|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:36:34|2026-12-12T21:50:02|00:13:28||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-02
2777495_18.batch|batch||COMPLETED|0:0|2026-12-12T21:36:34|2026-12-12T21:36:34|2026-12-12T21:50:02|00:13:28|2535740K||cpu=16,mem=64G,node=1|compute-4-02
2777495_19|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:39:05|2026-12-12T21:52:16|00:13:11||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-04
2777495_19.batch|batch||COMPLETED|0:0|2026-12-12T21:39:05|2026-12-12T21:39:05|2026-12-12T21:52:16|00:13:11|2591564K||cpu=16,mem=64G,node=1|compute-3-04
2777495_20|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:42:06|2026-12-12T21:51:37|00:09:31||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-05
2777495_20.batch|batch||COMPLETED|0:0|2026-12-12T21:42:06|2026-12-12T21:42:06|2026-12-12T21:51:37|00:09:31|2494896K||cpu=16,mem=64G,node=1|compute-3-05
2777495_21|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:42:36|2026-12-12T22:00:55|00:18:19||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-04
2777495_21.batch|batch||COMPLETED|0:0|2026-12-12T21:42:36|2026-12-12T21:42:36|2026-12-12T22:00:55|00:18:19|3096740K||cpu=16,mem=64G,node=1|compute-3-04
2777495_22|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:44:07|2026-12-12T22:03:47|00:19:40||64G|billing=16,cpu=16,mem=64G,node=1|compute-4-05
2777495_22.batch|batch||COMPLETED|0:0|2026-12-12T21:44:07|2026-12-12T21:44:07|2026-12-12T22:03:47|00:19:40|2513448K||cpu=16,mem=64G,node=1|compute-4-05
2777495_23|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:44:37|2026-12-12T21:55:07|00:10:30||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-07
2777495_23.batch|batch||COMPLETED|0:0|2026-12-12T21:44:37|2026-12-12T21:44:37|2026-12-12T21:55:07|00:10:30|2825272K||cpu=16,mem=64G,node=1|compute-3-07
2777495_24|q_inf1_base|long|COMPLETED|0:0|2026-12-12T21:21:43|2026-12-12T21:45:07|2026-12-12T21:58:17|00:13:10||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-04
2777495_24.batch|batch||COMPLETED|0:0|2026-12-12T21:45:07|2026-12-12T21:45:07|2026-12-12T21:58:17|00:13:10|2489984K||cpu=16,mem=64G,node=1|compute-3-04
2777496_25|q_inf1_smoke|long|RUNNING|0:0|2026-12-12T21:21:43|2026-12-12T21:21:59|Unknown|01:33:40||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-06
2777496_25.batch|batch||RUNNING|0:0|2026-12-12T21:21:59|2026-12-12T21:21:59|Unknown|01:33:40|||cpu=16,mem=64G,node=1|compute-3-06
2777496_26|q_inf1_smoke|long|RUNNING|0:0|2026-12-12T21:21:43|2026-12-12T21:21:59|Unknown|01:33:40||64G|billing=16,cpu=16,mem=64G,node=1|compute-3-06
2777496_26.batch|batch||RUNNING|0:0|2026-12-12T21:21:59|2026-12-12T21:21:59|Unknown|01:33:40|||cpu=16,mem=64G,node=1|compute-3-06
```

## tail $LF_WORK/inflow_v1/inf1_sep2023_leominster_20m_inflow/w9_stdout.txt

```
$ tail -n 80 /home/mgeldokla/scratch/lisflood/inflow_v1/inf1_sep2023_leominster_20m_inflow/w9_stdout.txt
21:23:27 w9 LISFLOOD-FP benchmark: sep2023_proto_inf1_sep2023_leominster_20m_inflow box (162000.0, 908000.0, 182000.0, 928000.0) res 20.0 m, 36 h from 2023-09-11T16:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
21:23:27 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
21:23:28 probe: {'quadrants': {'NW': 0.05369, 'NE': 0.00894, 'SW': 0.00894, 'SE': 0.00031}, 'flip_y': False, 'flip_x': False, 'scale': 1.0, 'probe_B_ratio': 1.0, 'convention': 'forward'}
21:23:28 elevation: 4 tiles of 10 m
21:23:29 edges (raw DEM at RES): N: nan 0, z 135.2..372.2, median 260.4, >1 m below inner 83 | S: nan 0, z 124.8..369.2, median 215.8, >1 m below inner 190 | W: nan 0, z 264.5..374.7, median 326.7, >1 m below inner 178 | E: nan 0, z 80.5..178.7, median 127.0, >1 m below inner 207
21:23:29 row 0 (north edge) every 20th cell: 359.7 371.9 357.2 346.8 331.5 311.8 298.8 302.3 278.1 251.6 250.7 267.8 280.4 307.0 318.1 318.2 318.2 303.5 292.5 260.7 225.7 245.7 282.6 271.4 279.9 298.5 299.0 303.4 248.4 261.8 275.5 239.0 208.8 165.9 189.0 181.0 174.1 155.1 179.0 162.9 135.2 158.8 175.9 178.5 185.8 177.6 170.7 167.8 158.1 164.3
21:23:29 row 1 every 20th cell: 359.2 370.3 357.2 347.0 331.9 312.1 299.7 301.3 278.9 253.3 251.2 267.6 278.2 306.1 318.7 318.2 318.2 304.1 293.2 260.6 229.1 245.9 282.8 270.7 280.7 297.3 296.3 302.3 247.4 258.1 274.2 238.0 213.2 166.0 187.5 179.5 172.6 154.3 177.9 162.3 134.8 158.2 176.6 178.6 185.3 176.4 170.7 167.2 159.1 164.7
21:23:29 grid 1000 x 1000 = 1.00 M cells at 20 m; sea 0.0%
21:23:29 NLCD impervious: 4/4 tiles, mean 12.2% paved
21:23:30 channels: 40,174 cells burnt, mean 0.14 m (volume-equivalent)
21:23:30 crossings: 616 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 180 notches joined to their outlet (355 cells)
21:23:32 LF_CHAN_ENFORCE=1: 6,562 of 42,240 channel cells lowered (mean 0.57 m, max 9.39 m, cap 10.0 m), 13 corner steps closed
21:23:33 depressions (4-connected): 17,849 cells carved (mean 0.31 m, max 3.93 m), 55 basins deeper than the cap kept, 1s
21:23:33 LF_LOSS=cn: AMC II, mean CN 63.5 (HSG A-D + NLCD impervious)
21:26:21 LF_PHASE: 0.0% of the precipitation frozen (max 0.0 mm water as snow), min 2 m temperature 17.7 C; 0 of 15 wet hours without a temperature (kept as rain)
21:26:21 rain: max 198 mm, mean 101 mm over 36 h; missing []
21:26:21 effective rain (CN) mean 32 mm of 101 mm (32%)
21:26:21 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 36}
21:26:21 edges (model DEM): N: nan 0, z 134.7..372.2, median 260.4, >1 m below inner 83 | S: nan 0, z 124.8..369.2, median 215.8, >1 m below inner 189 | W: nan 0, z 264.2..374.7, median 326.7, >1 m below inner 178 | E: nan 0, z 79.5..178.7, median 127.0, >1 m below inner 206
21:26:21 model row 0 every 20th cell: 359.7 371.9 357.2 346.8 331.5 311.8 298.8 302.3 278.1 251.6 250.7 267.8 280.4 307.0 318.1 318.2 318.2 303.5 292.5 260.7 225.7 245.7 282.6 271.4 279.9 298.5 299.0 303.4 248.4 261.8 275.5 239.0 208.8 165.9 189.0 181.0 174.1 155.1 179.0 162.9 134.7 158.8 175.9 178.5 185.8 177.6 170.7 167.8 158.1 164.3
21:26:21 edge flags: sea N/S/W/E 0/0/0/0, chan 51/43/23/39, water 45/18/70/57, rain total row 0 mean 20 mm vs box 32 mm
21:26:21 Manning n: channel/water 0.035, land mean 0.083
21:26:21 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 32.32 -> 24.34 mm (75% kept); solver infiltration off
21:26:23 LF_INFLOW_SCOPE=edge: 7 rivers enter the box (channel grid, >= 10 km2): E 286, S 70, W 42, N 29, N 25, N 21, S 17
21:26:55   NLDI basin 01094400 split=true: RuntimeError('HTTP 502')
21:26:56 inflow: basin 01094400 NORTH NASHUA RIVER AT FITCHBURG, MA: NLDI 171.7 km2 (USGS 166.3), 114.0 km2 in the box = 66%, basin bbox [160468, 915376, 178123, 936832]
21:27:28   NLDI basin 01094500 split=true: RuntimeError('HTTP 502')
21:27:30 inflow: basin 01094500 NORTH NASHUA RIVER NEAR LEOMINSTER, MA: NLDI 282.7 km2 (USGS 284.9), 195.5 km2 in the box = 69%, basin bbox [160468, 914407, 182967, 936832]
21:27:30 inflow: 10 flowline crossings of the box edge
21:27:30 inflow: grid entry E (182000, 916125) 285.58 km2: no matching NHDPlus V2 catchment, skipped
21:27:35 inflow: grid entry N (170055, 928000) 29.44 km2: no matching NHDPlus V2 catchment, skipped
21:27:36 inflow: grid entry N (175485, 928000) 25.48 km2: no matching NHDPlus V2 catchment, skipped
21:27:41 inflow: 14 entries after the grid scan (LF_INFLOW_SCOPE=edge)
21:29:37   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy0zNTI1M retry in 600 s
21:39:37   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy0zNTI1M retry in 600 s
21:49:38   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy0zNTI1M retry in 600 s
21:59:38   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy0zNTI1M retry in 60 s
22:00:41   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy0zNTM0N retry in 96 s
22:02:22   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy0zNTUyN retry in 167 s
22:05:16   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy0zNjQ2M retry in 358 s
22:11:32   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy0zODA3M retry in 600 s
22:21:48   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy0zOTExN retry in 125 s
22:24:16   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy00MDA4M retry in 600 s
22:34:19   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy00MDE1M retry in 600 s
22:44:36   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy00MTE4N retry in 283 s
22:50:05   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy00NDE3N retry in 600 s
```

## tail $LF_WORK/inflow_v1/inf1_aug2021_worcester_20m_inflow/w9_stdout.txt

```
$ tail -n 80 /home/mgeldokla/scratch/lisflood/inflow_v1/inf1_aug2021_worcester_20m_inflow/w9_stdout.txt
21:23:26 w9 LISFLOOD-FP benchmark: aug2021_proto_inf1_aug2021_worcester_20m_inflow box (168000.0, 875000.0, 188000.0, 895000.0) res 20.0 m, 18 h from 2021-08-19T09:00Z; GPU False, nvcc /cm/shared/spack/opt/spack/linux-x86_64/cuda-12.9.0-b3yzg3fcxtgvi3u437clhn4uigc3r2k3/bin/nvcc
21:23:26 built /home/mgeldokla/scratch/lisflood/build_cpu/lisflood (CUDA False) in 0s
21:23:26 probe: {'quadrants': {'NW': 0.05369, 'NE': 0.00894, 'SW': 0.00894, 'SE': 0.00031}, 'flip_y': False, 'flip_x': False, 'scale': 1.0, 'probe_B_ratio': 1.0, 'convention': 'forward'}
21:23:27 elevation: 4 tiles of 10 m
21:23:27 edges (raw DEM at RES): N: nan 0, z 93.3..321.6, median 176.3, >1 m below inner 131 | S: nan 0, z 86.9..241.9, median 169.3, >1 m below inner 170 | W: nan 0, z 145.2..331.1, median 245.7, >1 m below inner 206 | E: nan 0, z 75.8..189.5, median 113.2, >1 m below inner 103
21:23:27 row 0 (north edge) every 20th cell: 321.6 309.9 252.9 226.0 240.5 266.5 293.5 267.7 262.3 240.3 241.2 252.6 248.7 222.0 176.8 171.2 175.4 164.4 170.9 179.1 215.4 209.1 212.5 178.4 152.1 133.8 122.0 116.0 112.1 160.4 178.5 148.9 134.8 138.3 167.4 192.0 213.1 195.2 182.6 172.8 143.6 121.4 129.9 105.5 109.5 99.3 95.8 100.8 94.1 105.7
21:23:27 row 1 every 20th cell: 321.0 309.8 255.5 225.3 238.5 265.1 291.7 266.9 262.3 240.2 240.1 251.5 247.4 221.9 176.3 170.0 174.8 163.8 171.0 180.4 216.0 209.4 212.6 178.1 154.3 136.3 121.3 116.4 113.0 161.0 178.1 147.2 134.9 137.4 165.8 193.0 211.0 193.6 181.6 172.4 141.8 121.2 131.2 106.4 109.6 99.3 95.0 100.8 94.3 103.7
21:23:27 grid 1000 x 1000 = 1.00 M cells at 20 m; sea 0.0%
21:23:28 NLCD impervious: 4/4 tiles, mean 21.4% paved
21:23:28 channels: 59,305 cells burnt, mean 0.12 m (volume-equivalent)
21:23:29 crossings: 1347 road fills opened to the lowest ground within 40 m; LF_NOTCH_FIX=1: levels from the un-notched DEM, 416 notches joined to their outlet (813 cells)
21:23:30 LF_CHAN_ENFORCE=1: 12,295 of 63,952 channel cells lowered (mean 0.67 m, max 9.92 m, cap 10.0 m), 30 corner steps closed
21:23:32 depressions (4-connected): 22,814 cells carved (mean 0.34 m, max 3.92 m), 67 basins deeper than the cap kept, 2s
21:23:32 LF_LOSS=cn: AMC II, mean CN 64.2 (HSG A-D + NLCD impervious)
21:24:55 LF_PHASE: 0.0% of the precipitation frozen (max 0.0 mm water as snow), min 2 m temperature 20.1 C; 0 of 13 wet hours without a temperature (kept as rain)
21:24:55 rain: max 121 mm, mean 68 mm over 18 h; missing []
21:24:55 effective rain (CN) mean 17 mm of 68 mm (25%)
21:24:55 MRMS products (hours): {'AWS MultiSensor_QPE_01H_Pass2': 18}
21:24:55 edges (model DEM): N: nan 0, z 93.3..321.6, median 176.3, >1 m below inner 131 | S: nan 0, z 86.9..241.9, median 169.3, >1 m below inner 167 | W: nan 0, z 145.1..331.1, median 245.7, >1 m below inner 206 | E: nan 0, z 75.8..189.5, median 113.2, >1 m below inner 99
21:24:55 model row 0 every 20th cell: 321.6 309.9 252.9 226.0 240.5 266.5 293.5 267.7 262.3 240.3 241.2 252.6 248.7 222.0 176.8 171.2 175.4 164.4 170.9 179.1 215.4 209.1 212.5 178.4 152.1 133.8 122.0 116.0 112.1 160.4 178.5 148.9 134.8 138.3 167.4 192.0 213.1 195.2 182.6 172.8 143.6 121.4 129.9 105.5 109.5 99.3 95.8 100.4 94.1 105.7
21:24:55 edge flags: sea N/S/W/E 0/0/0/0, chan 39/52/54/55, water 42/71/27/75, rain total row 0 mean 8 mm vs box 17 mm
21:24:55 Manning n: channel/water 0.035, land mean 0.086
21:24:55 LF_INFIL_MODE=rain: 2 mm/h out of the hourly rain excess: mean 17.06 -> 13.32 mm (78% kept); solver infiltration off
21:24:57 LF_INFLOW_SCOPE=edge: 6 rivers enter the box (channel grid, >= 10 km2): W 59, E 19, E 13, N 13, W 12, N 11
21:25:31   NLDI basin 01109730 split=true: RuntimeError('HTTP 502')
21:25:32 inflow: basin 01109730 BLACKSTONE RIVER, W. MAIN ST., AT MILLBU: NLDI 185.7 km2 (USGS 184.9), 144.9 km2 in the box = 78%, basin bbox [164300, 876059, 178393, 898813]
21:26:04   NLDI basin 01110000 split=true: RuntimeError('HTTP 502')
21:26:05 inflow: basin 01110000 QUINSIGAMOND RIVER AT NORTH GRAFTON, MA: NLDI 66.3 km2 (USGS 66.3), 43.4 km2 in the box = 65%, basin bbox [175568, 884971, 183044, 900049]
21:26:38   NLDI basin 01110500 split=true: RuntimeError('HTTP 502')
21:26:39 inflow: basin 01110500 BLACKSTONE RIVER AT NORTHBRIDGE, MA: NLDI 365.4 km2 (USGS 365.2), 300.2 km2 in the box = 82%, basin bbox [164300, 874334, 188968, 900049]
21:26:39 inflow: 11 flowline crossings of the box edge
21:26:46 inflow: grid entry N (169335, 895000) 12.83 km2: no matching NHDPlus V2 catchment, skipped
21:26:47 inflow: grid entry W (168000, 888855) 12.02 km2: no matching NHDPlus V2 catchment, skipped
21:26:47 inflow: grid entry N (179355, 895000) 11.44 km2: no matching NHDPlus V2 catchment, skipped
21:26:47 inflow: 14 entries after the grid scan (LF_INFLOW_SCOPE=edge)
21:29:38   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy0zNjU2N retry in 600 s
21:39:38   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy0zNjU2N retry in 600 s
21:49:39   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy0zNjU2N retry in 600 s
21:59:39   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy0zNjU2N retry in 60 s
22:00:42   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy0zNzA1N retry in 96 s
22:02:22   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy0zNzEzM retry in 167 s
22:05:16   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy0zNzQxM retry in 358 s
22:11:30   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy0zODQxM retry in 600 s
22:21:36   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy0zODU4M retry in 137 s
22:24:16   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy00MDA4M retry in 600 s
22:34:21   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy00MDIyM retry in 600 s
22:44:23   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy00MDI5M retry in 296 s
22:50:10   http 429 https://api.waterdata.usgs.gov/ogcapi/v1/collections/monitoring-locations/items?cursor=VVNHUy00MjUwM retry in 600 s
```
