# Eco das Mares — Oakhaven Greybox generator
# Run inside Unreal Editor 5.4+ Python console:
# py "Content/Python/BuildOakhavenGreybox.py"
#
# Creates a deterministic blockout map and a NavMeshBoundsVolume.
# This does NOT bake/validate navigation; build and inspect it in the Editor.

import unreal

MAP_PATH = "/Game/Maps/L_Oakhaven_Greybox"

if unreal.EditorAssetLibrary.does_asset_exist(MAP_PATH):
    raise RuntimeError(
        "Greybox map already exists. Duplicate/backup it before regenerating: " + MAP_PATH
    )

unreal.EditorLevelLibrary.new_level(MAP_PATH)

cube = unreal.load_object(None, "/Engine/BasicShapes/Cube.Cube")
if not cube:
    raise RuntimeError("Could not load Engine BasicShapes Cube mesh.")

def spawn_block(label, location, scale, tags=None):
    actor = unreal.EditorLevelLibrary.spawn_actor_from_class(
        unreal.StaticMeshActor,
        unreal.Vector(location[0], location[1], location[2]),
        unreal.Rotator(0.0, 0.0, 0.0)
    )
    if not actor:
        raise RuntimeError("Failed to spawn block: " + label)
    actor.set_actor_label(label)
    actor.set_actor_scale3d(unreal.Vector(scale[0], scale[1], scale[2]))
    component = actor.get_component_by_class(unreal.StaticMeshComponent)
    component.set_static_mesh(cube)
    component.set_collision_profile_name("BlockAll")
    component.set_generate_overlap_events(False)
    if tags:
        for tag in tags:
            actor.tags.append(unreal.Name(tag))
    return actor

# Coordinate convention: Z is height; one cube unit is 100 cm.
# High-ground spine — intended to remain traversable in both tide phases.
spawn_block("P1_HighSpine_Central", (0, 0, 250), (14, 9, 5), ["Tide.Both", "Route.SafeSpine"])
spawn_block("P1_HighRidge_North", (0, 1450, 350), (16, 4, 7), ["Tide.Both", "Route.HighGround"])
spawn_block("P1_HighRidge_East", (1450, 450, 300), (5, 10, 6), ["Tide.Both", "Route.HighGround"])

# Low coastal shelves — accessible at low tide; deliberately below the spine.
spawn_block("P1_LowCoast_West", (-1900, 0, -100), (8, 9, 2), ["Tide.Low", "Route.Coast"])
spawn_block("P1_LowCoast_East", (2050, -250, -100), (7, 8, 2), ["Tide.Low", "Route.Coast"])
spawn_block("P1_LowCoast_South", (0, -2050, -100), (10, 5, 2), ["Tide.Low", "Route.Coast"])

# Tidal channel banks. The gap between them is intentional and must remain
# non-navigable when the water volume is introduced in the next map pass.
spawn_block("P1_ChannelBank_West", (-750, -1050, 0), (4, 6, 2), ["Tide.Both", "Landmark.Channel"])
spawn_block("P1_ChannelBank_East", (750, -1050, 0), (4, 6, 2), ["Tide.Both", "Landmark.Channel"])

# Simplified cave approach and chamber; geometry is a placeholder, not final art.
spawn_block("P1_CaveApproach", (0, 2050, 50), (5, 3, 2), ["Tide.Both", "Landmark.Cave"])
spawn_block("P1_CaveFloor", (0, 2700, 0), (6, 4, 2), ["Tide.Both", "Landmark.Cave"])
spawn_block("P1_CaveWall_Left", (-650, 2700, 250), (1, 4, 5), ["Tide.Both", "Landmark.Cave"])
spawn_block("P1_CaveWall_Right", (650, 2700, 250), (1, 4, 5), ["Tide.Both", "Landmark.Cave"])

# Memory anchor test pads on stable high ground.
spawn_block("P1_MemoryAnchor_Pad_Central", (0, 0, 525), (2, 2, 0.5), ["Tide.Both", "Landmark.MemoryAnchor"])
spawn_block("P1_MemoryAnchor_Pad_North", (0, 1450, 725), (2, 2, 0.5), ["Tide.Both", "Landmark.MemoryAnchor"])

# Player start on the central high-ground spine.
start = unreal.EditorLevelLibrary.spawn_actor_from_class(
    unreal.PlayerStart,
    unreal.Vector(0, 0, 520),
    unreal.Rotator(0.0, 0.0, 0.0)
)
if not start:
    raise RuntimeError("Failed to create PlayerStart.")
start.set_actor_label("P1_PlayerStart_Central")

# One encompassing nav bounds volume. Verify its brush bounds and NavMesh
# coverage visually in the editor; exact brush extents vary by engine setup.
nav_class = unreal.NavMeshBoundsVolume
nav = unreal.EditorLevelLibrary.spawn_actor_from_class(
    nav_class,
    unreal.Vector(0, 350, 100),
    unreal.Rotator(0.0, 0.0, 0.0)
)
if not nav:
    raise RuntimeError("Failed to create NavMeshBoundsVolume.")
nav.set_actor_label("P1_NavMeshBounds_Oakhaven")
nav.set_actor_scale3d(unreal.Vector(55, 55, 12))

unreal.EditorLevelLibrary.save_current_level()
unreal.log("Oakhaven Greybox created. Build Navigation, inspect P1_NavMeshBounds_Oakhaven, then run the P1 test matrix.")
