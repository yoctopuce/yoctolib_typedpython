# ********************************************************************
#
#  $Id: inventory.py 77663 2026-12-18 11:07:16Z seb $
#
#  Doc-Inventory example
#
#  You can find more information on our web site:
#   Typed Python API Reference:
#      https://www.yoctopuce.com/EN/doc/reference/yoctolib-typedpython-EN.html
#
# *********************************************************************

from yoctolib.yocto_api import YRefParam, YAPI, YModule


def main():
    errmsg = YRefParam()
    if YAPI.RegisterHub("127.0.0.1", errmsg) != YAPI.SUCCESS:
        print("YAPI.RegisterHub : " + str(errmsg))
        return

    print('Device list:')
    module = YModule.FirstModule()
    while module is not None:
        serial = module.get_serialNumber()
        product_name = module.get_productName()
        print(serial + ' (' + product_name + ')')
        module = module.nextModule()
    YAPI.FreeAPI()


if __name__ == '__main__':
    main()
