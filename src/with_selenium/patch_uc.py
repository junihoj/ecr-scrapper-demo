import os
import sys
import logging
import importlib.util

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | %(levelname)s | %(message)s',
    handlers=[
        logging.FileHandler("setup_patch.log"),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger("UC-Patcher")

def patch_undetected_chromedriver():
    logger.info("Starting the undetected-chromedriver patch process...")

    spec = importlib.util.find_spec("undetected_chromedriver")
    if not spec or not spec.origin:
        logger.error("undetected-chromedriver is not installed.")
        return

    package_dir = os.path.dirname(spec.origin)
    patcher_path = os.path.join(package_dir, 'patcher.py')
    
    try:
        with open(patcher_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # 1. Patch the Import
        old_import = "from distutils.version import LooseVersion"
        new_import = "from packaging.version import Version as LooseVersion"
        
        # 2. Patch the Attribute Access (Fixes your AttributeError)
        # We change 'release.version' to 'release.release'
        old_attr = "self.version_main = release.version[0]"
        new_attr = "self.version_main = release.release[0]"

        needs_patching = False

        if old_import in content:
            content = content.replace(old_import, new_import)
            logger.info("Applying import patch...")
            needs_patching = True

        if old_attr in content:
            content = content.replace(old_attr, new_attr)
            logger.info("Applying attribute access patch...")
            needs_patching = True

        if needs_patching:
            with open(patcher_path, 'w', encoding='utf-8') as f:
                f.write(content)
            logger.info("✅ Successfully patched patcher.py")
        else:
            logger.info("ℹ️ No patches needed or already applied.")

    except Exception as e:
        logger.exception(f"An error occurred while patching: {e}")

if __name__ == "__main__":
    patch_undetected_chromedriver()
