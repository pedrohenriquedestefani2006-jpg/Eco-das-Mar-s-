#pragma once

#include "CoreMinimal.h"
#include "Subsystems/WorldSubsystem.h"
#include "Simulation/EDMTideTypes.h"
#include "EDMLunarEventSubsystem.generated.h"

DECLARE_DYNAMIC_MULTICAST_DELEGATE_TwoParams(
    FEDMTidePhaseChanged,
    EEDMTidePhase, PreviousPhase,
    EEDMTidePhase, NewPhase
);

/**
 * Domain-event bridge. Presentation, audio and gameplay consumers subscribe
 * here; this subsystem does not own or calculate simulation state.
 */
UCLASS()
class ECODASMARES_API UEDMLunarEventSubsystem : public UWorldSubsystem
{
    GENERATED_BODY()

public:
    UPROPERTY(BlueprintAssignable, Category = "Eco das Mares|Events")
    FEDMTidePhaseChanged OnTidePhaseChanged;

    void PublishTidePhaseChanged(EEDMTidePhase PreviousPhase, EEDMTidePhase NewPhase);
};
