DEFAULT_MESSAGE_ENCODING = "utf-8"

LOGGER_ID_STRING = "Lap_pipeline.MachineProducers"
LOG_FILE_PATH = "./logs.txt"


THERMOCYCLER_DATA: list[str] = [
        r"/home/archardor/Desktop/Lab_Pipeline/clients/data_files/pcr_thermocycler/pcr_thermocycler_1.csv",
        r"/home/archardor/Desktop/Lab_Pipeline/clients/data_files/pcr_thermocycler/pcr_thermocycler_2.csv",
        r"/home/archardor/Desktop/Lab_Pipeline/clients/data_files/pcr_thermocycler/pcr_thermocycler_3.csv"
    ]

PHOTOMETER_DATA: list[str] = [
    r"/home/archardor/Desktop/Lab_Pipeline/clients/data_files/photometer/photometer_1.csv",
    r"/home/archardor/Desktop/Lab_Pipeline/clients/data_files/photometer/photometer_2.csv",
    r"/home/archardor/Desktop/Lab_Pipeline/clients/data_files/photometer/photometer_3.csv"
]