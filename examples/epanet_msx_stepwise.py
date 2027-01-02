"""
Basic example demonstrating how to run an EPANET-MSX simulation stepwise.
"""
from epanet_plus import EPyT, EpanetConstants

if __name__ == "__main__":
    
    epanet_api = EPyT("net2-cl2.inp", use_project=False)
    epanet_api.load_msx_file("net2-cl2.msx")

    # Enable online hydraulics
    epanet_api.MSXusehydonline(1)

    # Initialize water quality simulation
    epanet_api.MSXinit(0)

    while True:
        t, tleft = epanet_api.MSXstep()

        print(t, epanet_api.MSXgetqual(
            EpanetConstants.MSX_NODE, 2, 1
        ))

        if tleft <= 0:
            break

    epanet_api.close()