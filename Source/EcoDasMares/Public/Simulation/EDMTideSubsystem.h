#pragma once

#include "CoreMinimal.h"
#include "Subsystems/WorldSubsystem.h"
#include "Simulation/EDMTideTypes.h"
#include "EDMTideSubsystem.generated.h"

/**
 * Owns the authoritative tide phase for the current world.
 * Cycle timing and environmental curves are intentionally data-driven and
 * are not hard-coded until their canonical values are supplied.
 */
UCLASS()
class ECODASMARES_API UEDMTideSubsystem : public UWorldSubsystem
{
    GENERATED_BODY()

public:
    UFUNCTION(BlueprintPure, Category = "Eco das Mares|Tide")
    EEDMTidePhase GetCurrentPhase() const { return CurrentPhase; }

    UFUNCTION(BlueprintCallable, Category = "Eco das Mares|Tide")
    void SetTidePhase(EEDMTidePhase NewPhase);

private:
    UPROPERTY(VisibleInstanceOnly, BlueprintReadOnly, Category = "Eco das Mares|Tide", meta = (AllowPrivateAccess = "true"))
    EEDMTidePhase CurrentPhase = EEDMTidePhase::Low;
};
