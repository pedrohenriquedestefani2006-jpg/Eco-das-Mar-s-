#include "Core/EDMLunarEventSubsystem.h"

void UEDMLunarEventSubsystem::PublishTidePhaseChanged(
    const EEDMTidePhase PreviousPhase,
    const EEDMTidePhase NewPhase)
{
    OnTidePhaseChanged.Broadcast(PreviousPhase, NewPhase);
}
