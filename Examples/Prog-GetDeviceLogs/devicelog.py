import sys

from yoctolib.yocto_api import YRefParam, YAPI, YModule


def die(msg: str) -> None:
    YAPI.FreeAPI()
    sys.exit(msg + ' (check USB cable)')


def logfun(m: YModule, s: str) -> None:
    print(m.get_serialNumber() + ' : ' + s)


def deviceArrival(m: YModule) -> None:
    serial = m.get_serialNumber()
    print('Device arrival : ' + serial)
    m.registerLogCallback(logfun)


def deviceRemoval(m: YModule) -> None:
    print('Device removal : ' + m.get_serialNumber())


# Access local USB devices through VirtualHub, which must be running on this machine.
# If a password is set in VirtualHub, use "username:password@127.0.0.1" instead.
errmsg: YRefParam = YRefParam()
if YAPI.RegisterHub("127.0.0.1", errmsg) != YAPI.SUCCESS:
    sys.exit("RegisterHub failed: " + errmsg.value)

YAPI.RegisterDeviceArrivalCallback(deviceArrival)
YAPI.RegisterDeviceRemovalCallback(deviceRemoval)

print('Hit Ctrl-C to Stop ')
while True:
    YAPI.UpdateDeviceList(errmsg)  # traps plug/unplug events
    YAPI.Sleep(500, errmsg)  # traps others events
