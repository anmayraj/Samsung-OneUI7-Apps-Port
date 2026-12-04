import os, re

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DECOMPILED_DIR = os.path.join(ROOT_DIR, "notes", "decompiled_notes")
SMALI13_DIR = os.path.join(DECOMPILED_DIR, "smali_classes13")

# 1. Create SemFingerprintManager stub
fp_dir = os.path.join(SMALI13_DIR, "com", "samsung", "android", "bio", "fingerprint")
os.makedirs(fp_dir, exist_ok=True)
fp_smali = os.path.join(fp_dir, "SemFingerprintManager.smali")
with open(fp_smali, "w", encoding="utf-8") as f:
    f.write(""".class public Lcom/samsung/android/bio/fingerprint/SemFingerprintManager;
.super Ljava/lang/Object;

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public static createInstance(Landroid/content/Context;)Lcom/samsung/android/bio/fingerprint/SemFingerprintManager;
    .locals 1
    new-instance v0, Lcom/samsung/android/bio/fingerprint/SemFingerprintManager;
    invoke-direct {v0}, Lcom/samsung/android/bio/fingerprint/SemFingerprintManager;-><init>()V
    return-object v0
.end method

.method public hasEnrolledFingerprints()Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public hasEnrolledFingerprints(I)Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public isHardwareDetected()Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method
""")
print("[OK] Created SemFingerprintManager stub in smali_classes13")

# 2. Create SemEmergencyManager stub
em_dir = os.path.join(SMALI13_DIR, "com", "samsung", "android", "emergencymode")
os.makedirs(em_dir, exist_ok=True)
em_smali = os.path.join(em_dir, "SemEmergencyManager.smali")
with open(em_smali, "w", encoding="utf-8") as f:
    f.write(""".class public Lcom/samsung/android/emergencymode/SemEmergencyManager;
.super Ljava/lang/Object;

.method public constructor <init>()V
    .locals 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public static getInstance(Landroid/content/Context;)Lcom/samsung/android/emergencymode/SemEmergencyManager;
    .locals 1
    new-instance v0, Lcom/samsung/android/emergencymode/SemEmergencyManager;
    invoke-direct {v0}, Lcom/samsung/android/emergencymode/SemEmergencyManager;-><init>()V
    return-object v0
.end method

.method public static isEmergencyMode(Landroid/content/Context;)Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method

.method public isEmergencyMode()Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method
""")
print("[OK] Created SemEmergencyManager stub in smali_classes13")

# 3. Patch EmergencyManagerCompatImplFactory
em_factory = os.path.join(DECOMPILED_DIR, "smali_classes11", "com", "samsung", "android", "support", "senl", "nt", "platform", "framework", "sem", "emergencymode", "EmergencyManagerCompatImplFactory.smali")
if os.path.exists(em_factory):
    with open(em_factory, "r", encoding="utf-8") as f:
        c = f.read()
    c = re.sub(r"\.method public create\(I\)Lcom/samsung/android/support/senl/nt/platform/framework/sem/emergencymode/AbsEmergencyManagerCompatImplFactory\$IEmergencyManagerCompatImpl;.*?\.end method",
               """.method public create(I)Lcom/samsung/android/support/senl/nt/platform/framework/sem/emergencymode/AbsEmergencyManagerCompatImplFactory$IEmergencyManagerCompatImpl;
    .locals 1
    new-instance v0, Lcom/samsung/android/support/senl/nt/platform/framework/sem/emergencymode/AbsEmergencyManagerCompatImplFactory$EmergencyManagerCompatPureImpl;
    invoke-direct {v0}, Lcom/samsung/android/support/senl/nt/platform/framework/sem/emergencymode/AbsEmergencyManagerCompatImplFactory$EmergencyManagerCompatPureImpl;-><init>()V
    return-object v0
.end method""", c, flags=re.DOTALL)
    with open(em_factory, "w", encoding="utf-8") as f:
        f.write(c)
    print("[OK] Patched EmergencyManagerCompatImplFactory.smali")

# 4. Patch UserHandleCompatImplFactory
uh_factory = os.path.join(DECOMPILED_DIR, "smali_classes11", "com", "samsung", "android", "support", "senl", "nt", "platform", "framework", "sem", "os", "UserHandleCompatImplFactory.smali")
if os.path.exists(uh_factory):
    with open(uh_factory, "r", encoding="utf-8") as f:
        c = f.read()
    c = re.sub(r"\.method public create\(I\)Lcom/samsung/android/support/senl/nt/platform/framework/sem/os/AbsUserHandleCompatImplFactory\$IUserHandleCompatImpl;.*?\.end method",
               """.method public create(I)Lcom/samsung/android/support/senl/nt/platform/framework/sem/os/AbsUserHandleCompatImplFactory$IUserHandleCompatImpl;
    .locals 1
    new-instance v0, Lcom/samsung/android/support/senl/nt/platform/framework/sem/os/AbsUserHandleCompatImplFactory$UserHandleCompatPureImpl;
    invoke-direct {v0}, Lcom/samsung/android/support/senl/nt/platform/framework/sem/os/AbsUserHandleCompatImplFactory$UserHandleCompatPureImpl;-><init>()V
    return-object v0
.end method""", c, flags=re.DOTALL)
    with open(uh_factory, "w", encoding="utf-8") as f:
        f.write(c)
    print("[OK] Patched UserHandleCompatImplFactory.smali")

# 5. Patch FingerprintApi.smali
fp_api = os.path.join(DECOMPILED_DIR, "smali_classes9", "com", "samsung", "android", "support", "senl", "nt", "app", "biometrics", "fingerprint", "FingerprintApi.smali")
if os.path.exists(fp_api):
    with open(fp_api, "r", encoding="utf-8") as f:
        c = f.read()
    c = re.sub(r"\.method public final hasEnrolledFingerprint\(Landroid/content/Context;\)Z.*?\.end method",
               """.method public final hasEnrolledFingerprint(Landroid/content/Context;)Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method""", c, flags=re.DOTALL)
    c = re.sub(r"\.method public final isDeviceAvailable\(Landroid/content/Context;\)Z.*?\.end method",
               """.method public final isDeviceAvailable(Landroid/content/Context;)Z
    .locals 1
    const/4 v0, 0x0
    return v0
.end method""", c, flags=re.DOTALL)
    with open(fp_api, "w", encoding="utf-8") as f:
        f.write(c)
    print("[OK] Patched FingerprintApi.smali")

print("All Round 2 patches completed successfully!")
