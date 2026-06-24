from conan import ConanFile
from conan.tools.files import copy
import os


class STM32CubeG0Conan(ConanFile):
    name = "stm32cubeg0"
    version = "1.0.0"
    license = "BSD-3-Clause"
    description = "STM32CubeG0 HAL Driver + CMSIS sources and headers"
    url = "https://github.com/Gastronomous-Technologies/STM32CubeG0"
    no_copy_source = True
    exports_sources = (
        "Drivers/STM32G0xx_HAL_Driver/Src/*",
        "Drivers/STM32G0xx_HAL_Driver/Inc/*",
        "Drivers/CMSIS/Include/*",
        "Drivers/CMSIS/Device/ST/STM32G0xx/Include/*",
    )

    def package(self):
        copy(self, "*",
             src=os.path.join(self.source_folder, "Drivers"),
             dst=os.path.join(self.package_folder, "Drivers"))

    def package_info(self):
        self.cpp_info.includedirs = [
            "Drivers/STM32G0xx_HAL_Driver/Inc",
            "Drivers/STM32G0xx_HAL_Driver/Inc/Legacy",
            "Drivers/CMSIS/Include",
            "Drivers/CMSIS/Device/ST/STM32G0xx/Include",
        ]
        self.cpp_info.srcdirs = ["Drivers/STM32G0xx_HAL_Driver/Src"]
        self.cpp_info.defines = ["USE_HAL_DRIVER"]
