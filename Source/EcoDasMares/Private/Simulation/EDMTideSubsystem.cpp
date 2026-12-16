#include "Simulation/EDMTideSubsystem.h"
#include "Core/EDMLunarEventSubsystem.h"

void UEDMTideSubsystem::SetTidePhase(const EEDMTidePhase NewPhase)
{
    if (CurrentPhase == NewPhase)
    {
        return;
    }

    const EEDMTidePhase PreviousPhase = CurrentPhase;
    CurrentPhase = NewPhase;

    if (UWorld* World = GetWorld())
    {
        if (UEDMLunarEventSubsystem* Events = World->GetSubsystem<UEDMLunarEventSubsystem>())
        {
            Events->PublishTidePhaseChanged(PreviousPhase, NewPhase);
        }
    }
}
