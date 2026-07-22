import unreal

TARGET_FOLDER = "assistant_light"


def get_light_component(actor):
    try:
        if isinstance(actor, unreal.SpotLight):
            return actor.get_component_by_class(unreal.SpotLightComponent)
        if isinstance(actor, unreal.RectLight):
            return actor.get_component_by_class(unreal.RectLightComponent)
    except Exception:
        pass
    return None


def is_target_light(actor):
    try:
        is_supported = (
            isinstance(actor, unreal.SpotLight)
            or isinstance(actor, unreal.RectLight)
        )
        return is_supported and str(actor.get_folder_path()) == TARGET_FOLDER
    except Exception:
        return False


def write_property_if_available(light_component, property_name, value):
    try:
        light_component.get_editor_property(property_name)
    except Exception:
        return False

    try:
        light_component.set_editor_property(property_name, value)
        return True
    except Exception:
        return False


def configure_light_component(light_component):
    settings = (
        ("mobility", unreal.ComponentMobility.STATIC),
        ("cast_shadows", False),
        ("indirect_lighting_intensity", 0.0),
        ("source_radius", 0.0),
        ("soft_source_radius", 0.0),
        ("source_length", 0.0),
        ("use_temperature", False),
    )

    written_count = 0
    missing_count = 0

    for property_name, value in settings:
        if write_property_if_available(light_component, property_name, value):
            written_count += 1
        else:
            missing_count += 1

    return written_count, missing_count


def main():
    actor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)

    processed_count = 0
    written_count = 0
    missing_count = 0

    with unreal.ScopedEditorTransaction("Configure Target Folder Lights"):
        for actor in actor_subsystem.get_all_level_actors():
            if not is_target_light(actor):
                continue

            light_component = get_light_component(actor)
            if light_component is None:
                continue

            processed_count += 1
            light_component.modify()

            written, missing = configure_light_component(light_component)
            written_count += written
            missing_count += missing

    unreal.log("Processed {} lights.".format(processed_count))
    unreal.log("Written {} properties.".format(written_count))
    unreal.log("Skipped {} missing properties.".format(missing_count))


main()
