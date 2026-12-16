#pragma once

#include "CoreMinimal.h"
#include "EDMTideTypes.generated.h"

/** The two world states defined by the approved tide cycle. */
UENUM(BlueprintType)
enum class EEDMTidePhase : uint8
{
    Low UMETA(DisplayName = "Maré Baixa"),
    High UMETA(DisplayName = "Maré Alta")
};
