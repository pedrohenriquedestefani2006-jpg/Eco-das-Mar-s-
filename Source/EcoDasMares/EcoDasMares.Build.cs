using UnrealBuildTool;

public class EcoDasMares : ModuleRules
{
    public EcoDasMares(ReadOnlyTargetRules Target) : base(Target)
    {
        PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;
        PublicDependencyModuleNames.AddRange(new string[]
        {
            "Core", "CoreUObject", "Engine", "InputCore", "EnhancedInput",
            "MassEntity", "MassCommon", "MassGameplay", "Niagara"
        });
    }
}
