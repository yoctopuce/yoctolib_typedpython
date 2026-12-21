# ********************************************************************
#
#  $Id: helloworld.py 77645 2026-12-18 08:51:58Z seb $
#
#  An example that shows how to use a  Yocto-milliVolt-Rx-BNC
#
#  You can find more information on our web site:
#   Yocto-milliVolt-Rx-BNC documentation:
#      https://www.yoctopuce.com/EN/products/yocto-millivolt-rx-bnc/doc.html
#   Typed Python API Reference:
#      https://www.yoctopuce.com/EN/doc/reference/yoctolib-typedpython-EN.html
#
# *********************************************************************

import sys

from yoctolib.yocto_api import YAPI, YRefParam
from yoctolib.yocto_genericsensor import YGenericSensor


def die(msg):
    YAPI.FreeAPI()
    sys.exit(msg + ' (check USB cable)')


# Access local USB devices through VirtualHub, which must be running on this machine.
# If a password is set in VirtualHub, use "username:password@127.0.0.1" instead.
errmsg: YRefParam = YRefParam()
if YAPI.RegisterHub("127.0.0.1", errmsg) != YAPI.SUCCESS:
    sys.exit("RegisterHub failed: " + errmsg.value)

# To use a specific device, invoke the script as
#   python helloworld.py [serial_number]
# or
#   python helloworld.py [logical_name]
target: str = 'any'
if len(sys.argv) > 1:
    target = sys.argv[1]

if target == 'any':
    # retreive any genericSensor sensor
    func: YGenericSensor = YGenericSensor.FirstGenericSensor()
    if func is None:
        die('No Yocto-Color connected')
    target = func.get_serialNumber()

sensor: YGenericSensor = YGenericSensor.FindGenericSensor(target + '.genericSensor1')

if not (sensor.isOnline()):
    die('device not connected')

while sensor.isOnline():
    print("Voltage:  %f %s" % (sensor.get_currentValue(), sensor.get_unit()))
    print("  (Ctrl-C to stop)")
    YAPI.Sleep(1000)
YAPI.FreeAPI()
