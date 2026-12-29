#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Pawn.h"
#include "HRArcadeCarPawn.generated.h"

class UStaticMeshComponent;
class USpringArmComponent;
class UCameraComponent;

UCLASS()
class HORIZONRUSH_API AHRArcadeCarPawn : public APawn
{
    GENERATED_BODY()

public:
    AHRArcadeCarPawn();

protected:
    virtual void BeginPlay() override;
    virtual void SetupPlayerInputComponent(UInputComponent* PlayerInputComponent) override;

    void Steer(float Value);
    void Throttle(float Value);
    void Brake(float Value);
    void NitroPressed();
    void NitroReleased();

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Car")
    TObjectPtr<UStaticMeshComponent> CarBody;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Camera")
    TObjectPtr<USpringArmComponent> CameraBoom;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category="Camera")
    TObjectPtr<UCameraComponent> FollowCamera;

    UPROPERTY(EditAnywhere, Category="Driving")
    float DriveForce = 950000.0f;

    UPROPERTY(EditAnywhere, Category="Driving")
    float SteeringTorque = 420000.0f;

    UPROPERTY(EditAnywhere, Category="Driving")
    float NitroForce = 1500000.0f;

    UPROPERTY(EditAnywhere, Category="Driving")
    float MaxSpeedKmh = 220.0f;

    UPROPERTY(EditAnywhere, Category="Nitro")
    float NitroCapacity = 5.0f;

    UPROPERTY(EditAnywhere, Category="Nitro")
    float NitroRechargePerSecond = 0.35f;

    float ThrottleInput = 0.0f;
    float SteeringInput = 0.0f;
    float BrakeInput = 0.0f;
    float NitroRemaining = 5.0f;
    bool bNitroHeld = false;

    virtual void Tick(float DeltaSeconds) override;
};
