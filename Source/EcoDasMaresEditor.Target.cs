using UnrealBuildTool;

public class EcoDasMaresEditorTarget : TargetRules
{
    public EcoDasMaresEditorTarget(TargetInfo Target) : base(Target)
    {
        Type = TargetType.Editor;
        DefaultBuildSettings = BuildSettingsVersion.V5;
        IncludeOrderVersion = EngineIncludeOrderVersion.Unreal5_4;
        ExtraModuleNames.Add("EcoDasMares");
    }
}
