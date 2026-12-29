#include "HRArcadeCarPawn.h"
#include "Camera/CameraComponent.h"
#include "Components/StaticMeshComponent.h"
#include "GameFramework/SpringArmComponent.h"
#include "GameFramework/PlayerController.h"
#include "Engine/Engine.h"

AHRArcadeCarPawn::AHRArcadeCarPawn()
{
    PrimaryActorTick.bCanEverTick = true;

    CarBody = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("CarBody"));
    SetRootComponent(CarBody);
    CarBody->SetSimulatePhysics(true);
    CarBody->SetLinearDamping(0.18f);
    CarBody->SetAngularDamping(2.2f);
    CarBody->SetCollisionProfileName(TEXT("PhysicsActor"));

    CameraBoom = CreateDefaultSubobject<USpringArmComponent>(TEXT("CameraBoom"));
    CameraBoom->SetupAttachment(CarBody);
    CameraBoom->TargetArmLength = 650.0f;
    CameraBoom->SetRelativeLocation(FVector(0, 0, 150));
    CameraBoom->SetRelativeRotation(FRotator(-12, 0, 0));
    CameraBoom->bEnableCameraLag = true;
    CameraBoom->CameraLagSpeed = 5.0f;

    FollowCamera = CreateDefaultSubobject<UCameraComponent>(TEXT("FollowCamera"));
    FollowCamera->SetupAttachment(CameraBoom);
}

void AHRArcadeCarPawn::BeginPlay()
{
    Super::BeginPlay();
    NitroRemaining = NitroCapacity;
    if (APlayerController* PC = Cast<APlayerController>(GetController()))
    {
        EnableInput(PC);
    }
}

void AHRArcadeCarPawn::SetupPlayerInputComponent(UInputComponent* PlayerInputComponent)
{
    Super::SetupPlayerInputComponent(PlayerInputComponent);

    PlayerInputComponent->BindAxis(TEXT("HR_Throttle"), this, &AHRArcadeCarPawn::Throttle);
    PlayerInputComponent->BindAxis(TEXT("HR_Steer"), this, &AHRArcadeCarPawn::Steer);
    PlayerInputComponent->BindAxis(TEXT("HR_Brake"), this, &AHRArcadeCarPawn::Brake);
    PlayerInputComponent->BindAction(TEXT("HR_Nitro"), IE_Pressed, this, &AHRArcadeCarPawn::NitroPressed);
    PlayerInputComponent->BindAction(TEXT("HR_Nitro"), IE_Released, this, &AHRArcadeCarPawn::NitroReleased);
}

void AHRArcadeCarPawn::Throttle(float Value) { ThrottleInput = FMath::Clamp(Value, -1.0f, 1.0f); }
void AHRArcadeCarPawn::Steer(float Value) { SteeringInput = FMath::Clamp(Value, -1.0f, 1.0f); }
void AHRArcadeCarPawn::Brake(float Value) { BrakeInput = FMath::Clamp(Value, 0.0f, 1.0f); }
void AHRArcadeCarPawn::NitroPressed() { bNitroHeld = true; }
void AHRArcadeCarPawn::NitroReleased() { bNitroHeld = false; }

void AHRArcadeCarPawn::Tick(float DeltaSeconds)
{
    Super::Tick(DeltaSeconds);
    if (!CarBody || !CarBody->IsSimulatingPhysics()) return;

    const FVector Forward = CarBody->GetForwardVector();
    const float SpeedKmh = CarBody->GetPhysicsLinearVelocity().Size() * 0.036f;
    const bool bCanBoost = bNitroHeld && NitroRemaining > 0.0f && ThrottleInput > 0.0f;

    if (ThrottleInput > 0.0f && SpeedKmh < MaxSpeedKmh)
    {
        CarBody->AddForce(Forward * DriveForce * ThrottleInput);
    }
    else if (ThrottleInput < 0.0f)
    {
        CarBody->AddForce(-Forward * DriveForce * 0.45f * -ThrottleInput);
    }

    if (bCanBoost)
    {
        CarBody->AddForce(Forward * NitroForce);
        NitroRemaining = FMath::Max(0.0f, NitroRemaining - DeltaSeconds);
    }
    else
    {
        NitroRemaining = FMath::Min(NitroCapacity, NitroRemaining + NitroRechargePerSecond * DeltaSeconds);
    }

    if (BrakeInput > 0.0f)
    {
        CarBody->AddForce(-CarBody->GetPhysicsLinearVelocity() * 1800.0f * BrakeInput);
    }

    if (FMath::Abs(SteeringInput) > KINDA_SMALL_NUMBER && SpeedKmh > 2.0f)
    {
        const float SteeringScale = FMath::Clamp(SpeedKmh / 45.0f, 0.25f, 1.0f);
        CarBody->AddTorqueInRadians(FVector(0, 0, 1) * SteeringTorque * SteeringInput * SteeringScale);
    }

    if (GEngine)
    {
        const FString HUD = FString::Printf(TEXT("HORIZON RUSH | %3.0f km/h | NITRO %1.1f s"), SpeedKmh, NitroRemaining);
        GEngine->AddOnScreenDebugMessage(1, 0.0f, FColor::Cyan, HUD);
    }
}
