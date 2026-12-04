import os

helper_path = r'home_port\launcher\smali_classes6\android\window\RemoteAnimationRunnerHelper.smali'
os.makedirs(os.path.dirname(helper_path), exist_ok=True)

helper_content = '''\
.class public Landroid/window/RemoteAnimationRunnerHelper;
.super Ljava/lang/Object;
.source  RemoteAnimationRunnerHelper.java

# static fields
.field private static volatile sInstance:Landroid/window/RemoteAnimationRunnerHelper;


# direct methods
.method static constructor <clinit>()V
    .locals 1

    new-instance v0, Landroid/window/RemoteAnimationRunnerHelper;

    invoke-direct {v0}, Landroid/window/RemoteAnimationRunnerHelper;-><init>()V

    sput-object v0, Landroid/window/RemoteAnimationRunnerHelper;->sInstance:Landroid/window/RemoteAnimationRunnerHelper;

    return-void
.end method

.method public constructor <init>()V
    .locals 0

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method public static getInstance()Landroid/window/RemoteAnimationRunnerHelper;
    .locals 1

    sget-object v0, Landroid/window/RemoteAnimationRunnerHelper;->sInstance:Landroid/window/RemoteAnimationRunnerHelper;

    if-nez v0, :cond_0

    new-instance v0, Landroid/window/RemoteAnimationRunnerHelper;

    invoke-direct {v0}, Landroid/window/RemoteAnimationRunnerHelper;-><init>()V

    sput-object v0, Landroid/window/RemoteAnimationRunnerHelper;->sInstance:Landroid/window/RemoteAnimationRunnerHelper;

    :cond_0
    sget-object v0, Landroid/window/RemoteAnimationRunnerHelper;->sInstance:Landroid/window/RemoteAnimationRunnerHelper;

    return-object v0
.end method


# virtual methods
.method public clear()V
    .locals 0

    return-void
.end method

.method public interceptTransitionConsumed(Landroid/os/IBinder;)Z
    .locals 1

    const/4 v0, 0x0

    return v0
.end method

.method public mergeOrTransferAnimation(Landroid/os/IBinder;Landroid/window/TransitionInfo;Landroid/view/SurfaceControl;Landroid/os/IBinder;Landroid/window/IRemoteTransitionFinishedCallback;Landroid/util/ArrayMap;)Z
    .locals 1

    const/4 v0, 0x0

    return v0
.end method

.method public registerAnimCallback(ILjava/lang/Runnable;)V
    .locals 0

    return-void
.end method

.method public registerTargetsAppearedCallback(Landroid/view/IRemoteAnimationTargetAppearedCallback;)V
    .locals 0

    return-void
.end method

.method public setMergeAnimFilter(Ljava/util/function/Predicate;)V
    .locals 0

    return-void
.end method

.method public start(Landroid/window/TransitionInfo;)V
    .locals 0

    return-void
.end method
'''

with open(helper_path, 'w', encoding='utf-8') as f:
    f.write(helper_content)

print('Wrote helper to', helper_path)