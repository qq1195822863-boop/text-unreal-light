# -*- coding: utf-8 -*-

"""
UE5.5 Modular Texture Importer
Config.py
"""

# =====================================================
# Path
# =====================================================

SOURCE_ROOT = r"E:\UEEEEEEEEEEEEEEEEEEEEEEEEEEEEE_FBX\OUT BOX\blender----fbx\model\fbx_modularization\new\s_f_7\tex\s7_t2"

DEST_ROOT = "/Game/out-box/out_material_modularization/ss7/tx_2"

MASTER_MATERIAL_INSTANCE = (
    "/Game/out-box/out_fbx_modularization/"
    "small_stuff_3/fountain/f_m/new/NewMaterial1.NewMaterial1"
)

# =====================================================
# Import
# =====================================================

SUPPORTED_EXTENSIONS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".tga",
    ".bmp",
    ".tif",
    ".tiff",
    ".exr",
    ".hdr",
}

OVERWRITE_EXISTING = True
CREATE_MISSING_FOLDER = True
AUTO_SAVE = True
DRY_RUN = False

# =====================================================
# Prefix
# =====================================================

TEXTURE_PREFIX = "T_"
MATERIAL_PREFIX = "MI_"

# =====================================================
# Texture Detect
# =====================================================

TEXTURE_KEYWORDS = {

    "BaseColor":[
        "basecolor","base_color","albedo","diffuse","color"
    ],

    "Normal":[
        "normal","nrm","nor"
    ],

    "ORM":[
        "orm", "rma", "occlusionroughnessmetallic",
        "occlusion_roughness_metallic"
    ],

    "AO":[
        "ao","ambientocclusion"
    ],

    "Roughness":[
        "roughness","rough"
    ],

    "Metallic":[
        "metallic","metal"
    ],

    "Height":[
        "height","displacement"
    ],

    "Opacity":[
        "opacity","alpha"
    ],

    "Specular":[
        "specular","spec"
    ],

    "Emissive":[
        "emissive","emit"
    ]

}

# =====================================================
# Material Parameter
# =====================================================

TEXTURE_PARAMETER_MAP = {

    "BaseColor":"BaseColor",
    "Normal":"Normal",
    "ORM":"ORM",
    "AO":"AO",
    "Roughness":"Roughness",
    "Metallic":"Metallic",
    "Height":"Height",
    "Opacity":"Opacity",
    "Specular":"Specular",
    "Emissive":"Emissive"

}

# =====================================================
# Texture Setting
# =====================================================

TEXTURE_SETTINGS = {

    "BaseColor":{
        "Compression":"Default",
        "sRGB":True
    },

    "Normal":{
        "Compression":"NormalMap",
        "sRGB":False
    },

    "Emissive":{
        "Compression":"Default",
        "sRGB":True
    },

    "ORM":{
        "Compression":"Masks",
        "sRGB":False
    },

    "AO":{
        "Compression":"Masks",
        "sRGB":False
    },

    "Roughness":{
        "Compression":"Masks",
        "sRGB":False
    },

    "Metallic":{
        "Compression":"Masks",
        "sRGB":False
    },

    "Height":{
        "Compression":"Masks",
        "sRGB":False
    },

    "Opacity":{
        "Compression":"Masks",
        "sRGB":False
    },

    "Specular":{
        "Compression":"Masks",
        "sRGB":False
    },

    "Default":{
        "Compression":"Default",
        "sRGB":True
    }

}

# =====================================================
# Output
# =====================================================

LOG_NAME = "ImportLog.txt"

MANIFEST_NAME = "ImportManifest.json"

PRINT_CONSOLE = True
PRINT_UE_LOG = True


# This script is a single-file version of the original importer.  The
# configuration above used to live in ``Config.py``, while the remaining
# modules still access it as ``Config.<name>``.  Expose the same interface so
# those references work when the script is run directly from Unreal.
class Config:
    SOURCE_ROOT = SOURCE_ROOT
    DEST_ROOT = DEST_ROOT
    MASTER_MATERIAL_INSTANCE = MASTER_MATERIAL_INSTANCE

    SUPPORTED_EXTENSIONS = SUPPORTED_EXTENSIONS
    OVERWRITE_EXISTING = OVERWRITE_EXISTING
    CREATE_MISSING_FOLDER = CREATE_MISSING_FOLDER
    AUTO_SAVE = AUTO_SAVE
    DRY_RUN = DRY_RUN

    TEXTURE_PREFIX = TEXTURE_PREFIX
    MATERIAL_PREFIX = MATERIAL_PREFIX
    TEXTURE_KEYWORDS = TEXTURE_KEYWORDS
    TEXTURE_PARAMETER_MAP = TEXTURE_PARAMETER_MAP
    TEXTURE_SETTINGS = TEXTURE_SETTINGS

    LOG_NAME = LOG_NAME
    MANIFEST_NAME = MANIFEST_NAME
    PRINT_CONSOLE = PRINT_CONSOLE
    PRINT_UE_LOG = PRINT_UE_LOG
# -*- coding: utf-8 -*-

"""
UE5.5 Modular Texture Importer
Logger.py
"""

import datetime



class Logger:

    def __init__(self):

        self.lines = []

        self.info_count = 0
        self.warning_count = 0
        self.error_count = 0

        self.start_time = datetime.datetime.now()

    def _log(self, level, message):

        text = f"[{level}] {message}"

        self.lines.append(text)

        if Config.PRINT_CONSOLE:
            print(text)

        if level == "INFO":
            self.info_count += 1

        elif level == "WARNING":
            self.warning_count += 1

        elif level == "ERROR":
            self.error_count += 1

    def info(self, message):

        self._log("INFO", message)

    def warning(self, message):

        self._log("WARNING", message)

    def error(self, message):

        self._log("ERROR", message)

    def save(self):

        with open(
            Config.LOG_NAME,
            "w",
            encoding="utf-8"
        ) as f:

            f.write("\n".join(self.lines))

            f.write("\n\n")

            f.write("=" * 60 + "\n")

            f.write(f"INFO    : {self.info_count}\n")

            f.write(f"WARNING : {self.warning_count}\n")

            f.write(f"ERROR   : {self.error_count}\n")

            f.write("=" * 60 + "\n")

            cost = datetime.datetime.now() - self.start_time

            f.write(f"Elapsed : {cost}\n")


logger = Logger()


import os



# =====================================================
# Is Texture
# =====================================================

def is_texture(file_path):

    ext = os.path.splitext(file_path)[1].lower()

    return ext in Config.SUPPORTED_EXTENSIONS


# =====================================================
# Filename
# =====================================================

def get_filename(file_path):

    return os.path.splitext(os.path.basename(file_path))[0]


# =====================================================
# Extension
# =====================================================

def get_extension(file_path):

    return os.path.splitext(file_path)[1].lower()


# =====================================================
# Detect Texture Type
# =====================================================

def detect_texture_type(name):

    lower = name.lower()

    for tex_type, keywords in Config.TEXTURE_KEYWORDS.items():

        for keyword in keywords:

            if keyword.lower() in lower:

                return tex_type

    return "Default"


# =====================================================
# UE Texture Name
# =====================================================

def build_texture_name(file_path):
    """Create a stable, UE-safe asset name from the source image name."""
    import re
    filename = get_filename(file_path)
    # UE asset names must not contain spaces, dots, or punctuation such as '-'.
    safe_name = re.sub(r"[^A-Za-z0-9_]+", "_", filename)
    safe_name = re.sub(r"_+", "_", safe_name).strip("_")
    return Config.TEXTURE_PREFIX + (safe_name or "Texture")


# =====================================================
# Material Instance Name
# =====================================================

def build_material_name(folder_name):

    return Config.MATERIAL_PREFIX + folder_name


# =====================================================
# UE Folder
# =====================================================

def build_folder(folder_name):

    return Config.DEST_ROOT + "/" + folder_name


# =====================================================
# Texture Setting
# =====================================================

def get_texture_setting(texture_type):

    if texture_type in Config.TEXTURE_SETTINGS:

        return Config.TEXTURE_SETTINGS[texture_type]

    return Config.TEXTURE_SETTINGS["Default"]


# =====================================================
# Parameter Name
# =====================================================

def get_parameter(texture_type):

    if texture_type in Config.TEXTURE_PARAMETER_MAP:

        return Config.TEXTURE_PARAMETER_MAP[texture_type]

    return None
# =====================================================
# Folder Creator
# =====================================================

import unreal




asset_tools = unreal.AssetToolsHelpers.get_asset_tools()

editor_asset = unreal.EditorAssetLibrary


def create_folder(folder_name):

    path = Config.DEST_ROOT + "/" + folder_name

    if editor_asset.does_directory_exist(path):

        logger.info(f"Folder Exists : {path}")

        return path

    editor_asset.make_directory(path)

    logger.info(f"Folder Created : {path}")

    return path


def create_folder_path(path):
    """Create a virtual UE directory, including any missing parent folders."""
    current = ""
    for part in path.strip("/").split("/"):
        current += "/" + part
        if not editor_asset.does_directory_exist(current):
            editor_asset.make_directory(current)
            logger.info(f"Folder Created : {current}")
    return path


def create_all_folders(folder_names):

    result = []

    for folder in folder_names:

        result.append(create_folder(folder))

    return result
# =====================================================
# Texture Importer
# =====================================================

import os
import unreal




asset_tools = unreal.AssetToolsHelpers.get_asset_tools()


def import_texture(file_path, ue_folder):

    task = unreal.AssetImportTask()

    task.filename = file_path

    task.destination_path = ue_folder

    # Import under the UE naming convention instead of retaining the source
    # filename.  For example, "st7.2_Normal.png" becomes "T_st7_2_Normal".
    task.destination_name = build_texture_name(file_path)

    task.automated = True

    task.replace_existing = Config.OVERWRITE_EXISTING

    task.save = Config.AUTO_SAVE

    asset_tools.import_asset_tasks([task])

    logger.info(f"Import : {file_path} -> {ue_folder}/{task.destination_name}")

    return task


def import_folder(folder_path, ue_folder):
    """Recursively import all supported images and mirror child directories."""
    result = []

    for current_dir, _, files in os.walk(folder_path):
        relative_dir = os.path.relpath(current_dir, folder_path)
        target_folder = ue_folder
        if relative_dir != ".":
            target_folder += "/" + relative_dir.replace("\\", "/")

        create_folder_path(target_folder)

        for file in sorted(files):
            file_path = os.path.join(current_dir, file)
            if not is_texture(file_path):
                continue

            task = import_texture(file_path, target_folder)
            result.append((task, target_folder, build_texture_name(file_path)))

    return result
# =====================================================
# Texture Processor
# =====================================================

import unreal





def process_texture(texture):

    name = texture.get_name()

    tex_type = detect_texture_type(name)

    setting = get_texture_setting(tex_type)

    texture.set_editor_property(
        "srgb",
        setting["sRGB"]
    )

    compression = unreal.TextureCompressionSettings

    if setting["Compression"] == "NormalMap":

        texture.set_editor_property(
            "compression_settings",
            compression.TC_NORMALMAP
        )

    elif setting["Compression"] == "Masks":

        texture.set_editor_property(
            "compression_settings",
            compression.TC_MASKS
        )

    else:
        texture.set_editor_property(
            "compression_settings",
            compression.TC_DEFAULT
        )

    texture.post_edit_change()

    texture.mark_package_dirty()

    logger.info(f"Process : {name}")


def process_all(textures):

    for texture in textures:

        process_texture(texture)
        # =====================================================
# Material Instance
# =====================================================

import unreal





asset_tools = unreal.AssetToolsHelpers.get_asset_tools()

editor_asset = unreal.EditorAssetLibrary()


def create_material_instance(folder_name):

    destination = Config.DEST_ROOT + "/" + folder_name

    name = Config.MATERIAL_PREFIX + folder_name

    asset_path = destination + "/" + name

    # Re-running the importer must not fail merely because the instance
    # already exists.  Reuse the existing instance in that case.
    if editor_asset.does_asset_exist(asset_path):
        logger.info(f"MI Exists : {name}")
        return asset_path

    created = asset_tools.duplicate_asset(
        name,
        destination,
        Config.MASTER_MATERIAL_INSTANCE
    )

    if not created:
        logger.warning(f"MI not created : {name}")
        return None

    logger.info(f"MI : {name}")

    return asset_path


# =====================================================
# Bind Texture
# =====================================================

def bind_texture(material, texture):

    tex_name = texture.get_name()

    tex_type = detect_texture_type(tex_name)

    parameter = get_parameter(tex_type)

    if parameter is None:

        return

    unreal.MaterialEditingLibrary.set_material_instance_texture_parameter_value(

        material,

        parameter,

        texture

    )

    material.post_edit_change()

    material.mark_package_dirty()

    logger.info(f"Bind : {tex_name}")
    # =====================================================
# Main
# =====================================================

import os




def run():
    logger.info("========== START ==========")

    if not os.path.isdir(Config.SOURCE_ROOT):
        raise RuntimeError(f"Source folder does not exist: {Config.SOURCE_ROOT}")

    folders = sorted(
        f for f in os.listdir(Config.SOURCE_ROOT)
        if os.path.isdir(os.path.join(Config.SOURCE_ROOT, f))
    )
    logger.info(f"Source folders found: {', '.join(folders)}")

    for folder in folders:
        # A bad image in one folder must never prevent folders 2-5 from being
        # processed.  The error is recorded and the loop continues.
        try:
            disk_folder = os.path.join(Config.SOURCE_ROOT, folder)
            ue_folder = create_folder_path(build_folder(folder))
            imported_items = import_folder(disk_folder, ue_folder)
            textures = []

            for task, target_folder, asset_name in imported_items:
                object_paths = list(task.imported_object_paths)
                if not object_paths:
                    object_paths = [f"{target_folder}/{asset_name}.{asset_name}"]

                for obj in object_paths:
                    asset = unreal.load_asset(obj)
                    if asset:
                        textures.append(asset)
                        process_texture(asset)
                    else:
                        logger.error(f"Imported asset could not be loaded : {obj}")

            try:
                material_path = create_material_instance(folder)
                material = unreal.load_asset(material_path) if material_path else None
            except Exception as error:
                logger.warning(f"Material instance skipped for {folder}: {error}")
                material = None

            if material:
                for texture in textures:
                    bind_texture(material, texture)

            logger.info(
                f"Folder complete: {folder} | images: {len(imported_items)} | "
                f"loaded: {len(textures)}"
            )
        except Exception as error:
            logger.error(f"Folder failed but import will continue ({folder}): {error}")

    logger.info("========== FINISH ==========")

def main():
    logger.info("========================================")
    logger.info("UE5.5 Modular Texture Importer")
    logger.info("Version : 1.0")
    logger.info("========================================")

    try:
        run()
        logger.info("All Finished.")

    except Exception as e:
        logger.error(str(e))

    finally:
        logger.save()


if __name__ == "__main__":
    main()

   
