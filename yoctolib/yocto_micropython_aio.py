# -*- coding: utf-8 -*-
# ********************************************************************
#
#  $Id: yocto_micropython_aio.py version 2.1.17561 (build 77561) $
#
#  Asyncio implementation of YMicroPython
#
#  - - - - - - - - - License information: - - - - - - - - -
#
#  Copyright (C) 2011 and beyond by Yoctopuce Sarl, Switzerland.
#
#  Yoctopuce Sarl (hereafter Licensor) grants to you a perpetual
#  non-exclusive license to use, modify, copy and integrate this
#  file into your software for the sole purpose of interfacing
#  with Yoctopuce products.
#
#  You may reproduce and distribute copies of this file in
#  source or object form, as long as the sole purpose of this
#  code is to interface with Yoctopuce products. You must retain
#  this notice in the distributed source file.
#
#  You should refer to Yoctopuce General Terms and Conditions
#  for additional information regarding your rights and
#  obligations.
#
#  THE SOFTWARE AND DOCUMENTATION ARE PROVIDED 'AS IS' WITHOUT
#  WARRANTY OF ANY KIND, EITHER EXPRESS OR IMPLIED, INCLUDING
#  WITHOUT LIMITATION, ANY WARRANTY OF MERCHANTABILITY, FITNESS
#  FOR A PARTICULAR PURPOSE, TITLE AND NON-INFRINGEMENT. IN NO
#  EVENT SHALL LICENSOR BE LIABLE FOR ANY INCIDENTAL, SPECIAL,
#  INDIRECT OR CONSEQUENTIAL DAMAGES, LOST PROFITS OR LOST DATA,
#  COST OF PROCUREMENT OF SUBSTITUTE GOODS, TECHNOLOGY OR
#  SERVICES, ANY CLAIMS BY THIRD PARTIES (INCLUDING BUT NOT
#  LIMITED TO ANY DEFENSE THEREOF), ANY CLAIMS FOR INDEMNITY OR
#  CONTRIBUTION, OR OTHER SIMILAR COSTS, WHETHER ASSERTED ON THE
#  BASIS OF CONTRACT, TORT (INCLUDING NEGLIGENCE), BREACH OF
#  WARRANTY, OR OTHERWISE.
#
# *********************************************************************
"""
Yoctopuce library: Asyncio implementation of YMicroPython
version: PATCH_WITH_VERSION
requires: yocto_api_aio
provides: YMicroPython
"""
from __future__ import annotations

import sys

# On MicroPython, code below will be wiped out at compile time
if sys.implementation.name != "micropython":
    # In CPython, enable edit-time type checking, including Final declaration
    from typing import Any, Union, Final
    from collections.abc import Callable, Awaitable
    const = lambda obj: obj
    _IS_MICROPYTHON = False
else:
    # In our micropython VM, common generic types are global built-ins
    # Others such as TypeVar should be avoided when using micropython,
    # as they produce overhead in runtime code
    # Final is translated into const() expressions before compilation
    _IS_MICROPYTHON: Final[bool] = True # noqa

from .yocto_api_aio import (
    YAPIContext, YAPI, YAPI_Exception, HwId, hwid2str, YFunction, xbytearray, xarray
)

async def yInternalEventCallback(obj: YMicroPython, value: str):
    await obj._internalEventHandler(value)

# --- (generated code: YMicroPython class start)
if not _IS_MICROPYTHON:
    # For CPython, use strongly typed callback types
    try:
        YMicroPythonValueCallback = Union[Callable[['YMicroPython', str], Any], None]
        YMicroPythonLogCallback = Union[Callable[['YMicroPython', str], Any], None]
    except TypeError:
        YMicroPythonValueCallback = Union[Callable, Awaitable]
        YMicroPythonLogCallback = Union[Callable, Awaitable]

# noinspection PyProtectedMember
class YMicroPython(YFunction):
    """
    The YMicroPython class provides control of the MicroPython interpreter
    that can be found on some Yoctopuce devices.

    """
    # --- (end of generated code: YMicroPython class start)
    if not _IS_MICROPYTHON:
        # --- (generated code: YMicroPython return codes)
        LASTMSG_INVALID: Final[str] = YAPI.INVALID_STRING
        HEAPUSAGE_INVALID: Final[int] = YAPI.INVALID_UINT
        HEAPFRAG_INVALID: Final[int] = YAPI.INVALID_UINT
        XHEAPUSAGE_INVALID: Final[int] = YAPI.INVALID_UINT
        STACKUSAGE_INVALID: Final[int] = YAPI.INVALID_UINT
        CURRENTSCRIPT_INVALID: Final[str] = YAPI.INVALID_STRING
        STARTUPSCRIPT_INVALID: Final[str] = YAPI.INVALID_STRING
        STARTUPDELAY_INVALID: Final[float] = YAPI.INVALID_DOUBLE
        COMMAND_INVALID: Final[str] = YAPI.INVALID_STRING
        VMSTATE_UNAVAILABLE: Final[int] = 0
        VMSTATE_RESET: Final[int] = 1
        VMSTATE_PENDING: Final[int] = 2
        VMSTATE_RUNNING: Final[int] = 3
        VMSTATE_PAUSED: Final[int] = 4
        VMSTATE_IDLE: Final[int] = 5
        VMSTATE_ERROR: Final[int] = 6
        VMSTATE_INVALID: Final[int] = -1
        DEBUGMODE_OFF: Final[int] = 0
        DEBUGMODE_ON: Final[int] = 1
        DEBUGMODE_INVALID: Final[int] = -1
        # --- (end of generated code: YMicroPython return codes)

    # --- (generated code: YMicroPython attributes declaration)
    _valueCallback: YMicroPythonValueCallback
    _logCallback: YMicroPythonLogCallback
    _isFirstCb: bool
    _prevCbPos: int
    _logPos: int
    _prevPartialLog: str
    # --- (end of generated code: YMicroPython attributes declaration)


    def __init__(self, yctx: YAPIContext, func: str):
        super().__init__(yctx, 'MicroPython', func)
        # --- (generated code: YMicroPython constructor)
        self._isFirstCb = False
        self._prevCbPos = 0
        self._logPos = 0
        self._prevPartialLog = ''
        # --- (end of generated code: YMicroPython constructor)

    # --- (generated code: YMicroPython implementation)
    @classmethod
    def FindMicroPython(cls, func: str) -> YMicroPython:
        """
        Retrieves a MicroPython interpreter for a given identifier.
        The identifier can be specified using several formats:

        - FunctionLogicalName
        - ModuleSerialNumber.FunctionIdentifier
        - ModuleSerialNumber.FunctionLogicalName
        - ModuleLogicalName.FunctionIdentifier
        - ModuleLogicalName.FunctionLogicalName


        This function does not require that the MicroPython interpreter is online at the time
        it is invoked. The returned object is nevertheless valid.
        Use the method YMicroPython.isOnline() to test if the MicroPython interpreter is
        indeed online at a given time. In case of ambiguity when looking for
        a MicroPython interpreter by logical name, no error is notified: the first instance
        found is returned. The search is performed first by hardware name,
        then by logical name.

        If a call to this object's is_online() method returns FALSE although
        you are certain that the matching device is plugged, make sure that you did
        call registerHub() at application initialization time.

        @param func : a string that uniquely characterizes the MicroPython interpreter, for instance
                MyDevice.microPython.

        @return a YMicroPython object allowing you to drive the MicroPython interpreter.
        """
        return cls.FindMicroPythonInContext(YAPI, func)

    @classmethod
    def FindMicroPythonInContext(cls, yctx: YAPIContext, func: str) -> YMicroPython:
        """
        Retrieves a MicroPython interpreter for a given identifier in a YAPI context.
        The identifier can be specified using several formats:

        - FunctionLogicalName
        - ModuleSerialNumber.FunctionIdentifier
        - ModuleSerialNumber.FunctionLogicalName
        - ModuleLogicalName.FunctionIdentifier
        - ModuleLogicalName.FunctionLogicalName


        This function does not require that the MicroPython interpreter is online at the time
        it is invoked. The returned object is nevertheless valid.
        Use the method YMicroPython.isOnline() to test if the MicroPython interpreter is
        indeed online at a given time. In case of ambiguity when looking for
        a MicroPython interpreter by logical name, no error is notified: the first instance
        found is returned. The search is performed first by hardware name,
        then by logical name.

        @param yctx : a YAPI context
        @param func : a string that uniquely characterizes the MicroPython interpreter, for instance
                MyDevice.microPython.

        @return a YMicroPython object allowing you to drive the MicroPython interpreter.
        """
        obj: Union[YMicroPython, None] = yctx._findInCache('MicroPython', func)
        if obj:
            return obj
        return YMicroPython(yctx, func)

    @classmethod
    def FirstMicroPython(cls) -> Union[YMicroPython, None]:
        """
        Starts the enumeration of MicroPython interpreters currently accessible.
        Use the method YMicroPython.nextMicroPython() to iterate on
        next MicroPython interpreters.

        @return a pointer to a YMicroPython object, corresponding to
                the first MicroPython interpreter currently online, or a None pointer
                if there are none.
        """
        return cls.FirstMicroPythonInContext(YAPI)

    @classmethod
    def FirstMicroPythonInContext(cls, yctx: YAPIContext) -> Union[YMicroPython, None]:
        """
        Starts the enumeration of MicroPython interpreters currently accessible.
        Use the method YMicroPython.nextMicroPython() to iterate on
        next MicroPython interpreters.

        @param yctx : a YAPI context.

        @return a pointer to a YMicroPython object, corresponding to
                the first MicroPython interpreter currently online, or a None pointer
                if there are none.
        """
        hwid: Union[HwId, None] = yctx._firstHwId('MicroPython')
        if hwid:
            return cls.FindMicroPythonInContext(yctx, hwid2str(hwid))
        return None

    def nextMicroPython(self) -> Union[YMicroPython, None]:
        """
        Continues the enumeration of MicroPython interpreters started using yFirstMicroPython().
        Caution: You can't make any assumption about the returned MicroPython interpreters order.
        If you want to find a specific a MicroPython interpreter, use MicroPython.findMicroPython()
        and a hardwareID or a logical name.

        @return a pointer to a YMicroPython object, corresponding to
                a MicroPython interpreter currently online, or a None pointer
                if there are no more MicroPython interpreters to enumerate.
        """
        next_hwid: Union[HwId, None] = None
        try:
            next_hwid = self._yapi._nextHwId('MicroPython', self.get_hwId())
        except YAPI_Exception:
            pass
        if next_hwid:
            return self.FindMicroPythonInContext(self._yapi, hwid2str(next_hwid))
        return None

    async def get_lastMsg(self) -> str:
        """
        Returns the last message produced by a python script.

        @return a string corresponding to the last message produced by a python script

        On failure, throws an exception or returns YMicroPython.LASTMSG_INVALID.
        """
        json_val: Union[str, None] = await self._fromCache("lastMsg")
        if json_val is None:
            return YMicroPython.LASTMSG_INVALID
        return json_val

    async def get_heapUsage(self) -> int:
        """
        Returns the percentage of MicroPython main memory in use,
        as observed at the end of the last garbage collection.

        @return an integer corresponding to the percentage of MicroPython main memory in use,
                as observed at the end of the last garbage collection

        On failure, throws an exception or returns YMicroPython.HEAPUSAGE_INVALID.
        """
        json_val: Union[int, None] = await self._fromCache("heapUsage")
        if json_val is None:
            return YMicroPython.HEAPUSAGE_INVALID
        return json_val

    async def get_heapFrag(self) -> int:
        """
        Returns the fragmentation ratio of MicroPython main memory,
        as observed at the end of the last garbage collection.

        @return an integer corresponding to the fragmentation ratio of MicroPython main memory,
                as observed at the end of the last garbage collection

        On failure, throws an exception or returns YMicroPython.HEAPFRAG_INVALID.
        """
        json_val: Union[int, None] = await self._fromCache("heapFrag")
        if json_val is None:
            return YMicroPython.HEAPFRAG_INVALID
        return json_val

    async def get_xheapUsage(self) -> int:
        """
        Returns the percentage of MicroPython external memory in use,
        as observed at the end of the last garbage collection.

        @return an integer corresponding to the percentage of MicroPython external memory in use,
                as observed at the end of the last garbage collection

        On failure, throws an exception or returns YMicroPython.XHEAPUSAGE_INVALID.
        """
        json_val: Union[int, None] = await self._fromCache("xheapUsage")
        if json_val is None:
            return YMicroPython.XHEAPUSAGE_INVALID
        return json_val

    async def get_stackUsage(self) -> int:
        """
        Returns the maximum percentage of MicroPython call stack in use,
        as observed at the end of the last garbage collection.

        @return an integer corresponding to the maximum percentage of MicroPython call stack in use,
                as observed at the end of the last garbage collection

        On failure, throws an exception or returns YMicroPython.STACKUSAGE_INVALID.
        """
        json_val: Union[int, None] = await self._fromCache("stackUsage")
        if json_val is None:
            return YMicroPython.STACKUSAGE_INVALID
        return json_val

    async def get_vmState(self) -> int:
        """
        Returns the current state of the virtual machine.

        @return a value among YMicroPython.VMSTATE_UNAVAILABLE, YMicroPython.VMSTATE_RESET,
        YMicroPython.VMSTATE_PENDING, YMicroPython.VMSTATE_RUNNING, YMicroPython.VMSTATE_PAUSED,
        YMicroPython.VMSTATE_IDLE and YMicroPython.VMSTATE_ERROR corresponding to the current state of the
        virtual machine

        On failure, throws an exception or returns YMicroPython.VMSTATE_INVALID.
        """
        json_val: Union[int, None] = await self._fromCache("vmState")
        if json_val is None:
            return YMicroPython.VMSTATE_INVALID
        return json_val

    async def get_currentScript(self) -> str:
        """
        Returns the name of currently active script, if any.

        @return a string corresponding to the name of currently active script, if any

        On failure, throws an exception or returns YMicroPython.CURRENTSCRIPT_INVALID.
        """
        json_val: Union[str, None] = await self._fromCache("currentScript")
        if json_val is None:
            return YMicroPython.CURRENTSCRIPT_INVALID
        return json_val

    async def set_currentScript(self, newval: str) -> int:
        """
        Stops current running script, and/or selects a script to run immediately in a
        fresh new environment. If the MicroPython interpreter is busy running a script,
        this function will abort it immediately and reset the execution environment.
        If a non-empty string is given as argument, the new script will be started.

        @param newval : a string

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        rest_val = newval
        return await self._setAttr("currentScript", rest_val)

    async def get_startupScript(self) -> str:
        """
        Returns the name of the script to run when the device is powered on.

        @return a string corresponding to the name of the script to run when the device is powered on

        On failure, throws an exception or returns YMicroPython.STARTUPSCRIPT_INVALID.
        """
        json_val: Union[str, None] = await self._fromCache("startupScript")
        if json_val is None:
            return YMicroPython.STARTUPSCRIPT_INVALID
        return json_val

    async def set_startupScript(self, newval: str) -> int:
        """
        Changes the script to run when the device is powered on.
        Remember to call the saveToFlash() method of the module if the
        modification must be kept.

        @param newval : a string corresponding to the script to run when the device is powered on

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        rest_val = newval
        return await self._setAttr("startupScript", rest_val)

    async def set_startupDelay(self, newval: float) -> int:
        """
        Changes the wait time before running the startup script on power on, between 0.1
        second and 25 seconds. Remember to call the saveToFlash() method of the
        module if the modification must be kept.

        @param newval : a floating point number corresponding to the wait time before running the startup
        script on power on, between 0.1
                second and 25 seconds

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        rest_val = str(int(round(newval * 65536.0, 1)))
        return await self._setAttr("startupDelay", rest_val)

    async def get_startupDelay(self) -> float:
        """
        Returns the wait time before running the startup script on power on,
        measured in seconds.

        @return a floating point number corresponding to the wait time before running the startup script on power on,
                measured in seconds

        On failure, throws an exception or returns YMicroPython.STARTUPDELAY_INVALID.
        """
        json_val: Union[float, None] = await self._fromCache("startupDelay")
        if json_val is None:
            return YMicroPython.STARTUPDELAY_INVALID
        return round(json_val / 65.536) / 1000.0

    async def get_debugMode(self) -> int:
        """
        Returns the activation state of MicroPython debugging interface.

        @return either YMicroPython.DEBUGMODE_OFF or YMicroPython.DEBUGMODE_ON, according to the activation
        state of MicroPython debugging interface

        On failure, throws an exception or returns YMicroPython.DEBUGMODE_INVALID.
        """
        json_val: Union[int, None] = await self._fromCache("debugMode")
        if json_val is None:
            return YMicroPython.DEBUGMODE_INVALID
        return json_val

    async def set_debugMode(self, newval: int) -> int:
        """
        Changes the activation state of MicroPython debugging interface.

        @param newval : either YMicroPython.DEBUGMODE_OFF or YMicroPython.DEBUGMODE_ON, according to the
        activation state of MicroPython debugging interface

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        rest_val = "1" if newval > 0 else "0"
        return await self._setAttr("debugMode", rest_val)

    async def get_command(self) -> str:
        json_val: Union[str, None] = await self._fromCache("command")
        if json_val is None:
            return YMicroPython.COMMAND_INVALID
        return json_val

    async def set_command(self, newval: str) -> int:
        rest_val = newval
        return await self._setAttr("command", rest_val)

    if not _IS_MICROPYTHON:
        async def registerValueCallback(self, callback: YMicroPythonValueCallback) -> int:
            """
            Registers the callback function that is invoked on every change of advertised value.
            The callback is then invoked only during the execution of ySleep or yHandleEvents.
            This provides control over the time when the callback is triggered. For good responsiveness,
            remember to call one of these two functions periodically. The callback is called once juste after beeing
            registered, passing the current advertised value  of the function, provided that it is not an empty string.
            To unregister a callback, pass a None pointer as argument.

            @param callback : the callback function to call, or a None pointer. The callback function should take two
                    arguments: the function object of which the value has changed, and the character string describing
                    the new advertised value.
            @noreturn
            """
            return await super().registerValueCallback(callback)

    async def eval(self, pythonExpr: str) -> str:
        """
        Submit a short expression to MicroPython interpreter, and return
        the output produced by its evaluation.

        There is no implicit reset of the MicroPython virtual machine
        with this function: all global symbols defined by code that
        has run since last reset can be accessed freely. But if the
        interpreter is not at rest when the function is invoked, the
        call will fail.

        Use method reset() if you need to start
        from a fresh environment before starting the evaluation.

        The expression is limited to about 120 ASCII characters.
        If you need to evaluate more complex code, use the exec()
        method to define it as a function, check for exec completion
        using get_vmState() and then use eval()
        actually run that function and capture its output.

        @param pythonExpr : Short Python expression to be evaluated

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        state: str
        content: xarray
        endPos: int
        lenLen: int
        lenStr: str
        res: int
        url: str
        contentStr: str
        # Make sure the VM is ready to handle the evaluation

        state = (await self.get_advertisedValue())[0: 0 + 1]
        if not (("zix").find(state) >= 0):
            self._throw(YAPI.DEVICE_BUSY, "MicroPython VM is not at rest")
            return ""
        # Retrieve current MicroPython console position (avoid transmitting current content if possible)
        content = await self._download("mpy.txt?pos=2111222333")
        endPos = len(content) - 1
        while (endPos >= 0) and(content[endPos] != 64):
            endPos = endPos - 1
        if not (endPos > 0):
            self._throw(YAPI.IO_ERROR, "failed to download MicroPython logs")
            return ""
        lenLen = len(content) - endPos - 1
        lenStr = content[endPos + 1:endPos + 1+lenLen].decode('utf-8')
        # trigger the evaluation
        res = await self.set_command("?%s" % pythonExpr)
        if not (res == YAPI.SUCCESS):
            self._throw(res, "failed to trigger evaluation")
            return ""
        # wait for the evaluation to complete
        state = (await self.get_advertisedValue())[0: 0 + 1]
        while ("ix").find(state) < 0:
            await YAPI.Sleep(50)
            state = (await self.get_advertisedValue())[0: 0 + 1]
        # download the logs after the evaluation
        url = "mpy.txt?pos=%s" % lenStr
        content = await self._download(url)
        endPos = len(content) - 1
        while (endPos >= 0) and(content[endPos] != 64):
            endPos = endPos - 1
        if not (endPos > 0):
            self._throw(YAPI.IO_ERROR, "failed to download MicroPython logs")
            return ""
        contentStr = content[0:endPos - 1].decode('utf-8')
        return contentStr

    async def exec(self, codeName: str, mpyCode: xarray) -> int:
        """
        Submit Python code for execution in the MicroPython interpreter.
        If the MicroPython interpreter is busy, this function will
        block until it becomes available. The code is then uploaded,
        compiled unless it is already a MicroPython precompiled file,
        and executed on the fly, without beeing stored on the device
        filesystem. This method does not wait for the completion
        if the code execution.

        There is no implicit reset of the MicroPython interpreter with
        this function. Use method reset() if you need to start
        from a fresh environment to run your code.

        Note that although MicroPython is mostly compatible with recent Python 3.x
        interpreters, the limited ressources on the device impose some restrictions,
        in particular regarding the libraries that can be used. Please refer to
        the documentation for more details.

        @param codeName : name of the code buffer, with a .py extension
                for source code and a .mpy extension for a precompiled file.
        @param mpyCode : binary buffer containing MicroPython code to execute

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        fullname: str
        res: int
        fullname = "mpy:%s" % codeName
        res = await self._upload(fullname, mpyCode)
        return res

    async def reset(self) -> int:
        """
        Stops current execution, and reset the MicroPython interpreter to initial state.
        All global variables are cleared, and all imports are forgotten.

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        res: int
        state: str

        res = await self.set_command("Z")
        if not (res == YAPI.SUCCESS):
            self._throw(YAPI.IO_ERROR, "unable to trigger MicroPython reset")
            return YAPI.IO_ERROR
        # Wait until the reset is effective
        state = (await self.get_advertisedValue())[0: 0 + 1]
        while not (state == "z"):
            await YAPI.Sleep(50)
            state = (await self.get_advertisedValue())[0: 0 + 1]
        return YAPI.SUCCESS

    async def run(self, codeFileName: str) -> int:
        """
        Reset the MicroPython interpreter to its initial state, and start the specified
        program, which must have been previously uploaded to the device.

        @param codeFileName : filename of the MicroPython code to run

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        currentScript: str

        currentScript = await self.get_currentScript()
        if currentScript == codeFileName:
            # set_currentScript does nothing when the script name is unchanged,
            # so in this case we need to force a VM reset
            await self.set_command("Z")
        return await self.set_currentScript(codeFileName)

    async def clearLogs(self) -> int:
        """
        Clears MicroPython interpreter console log buffer.

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        res: int

        res = await self.set_command("z")
        return res

    async def get_lastLogs(self) -> str:
        """
        Returns a string with last logs of the MicroPython interpreter.
        This method return only logs that are still in the module.

        @return a string with last MicroPython logs.
                On failure, throws an exception or returns  YAPI.INVALID_STRING.
        """
        buff: xarray
        bufflen: int

        buff = await self._download("mpy.txt")
        bufflen = len(buff) - 1
        while (bufflen > 0) and(buff[bufflen] != 64):
            bufflen = bufflen - 1
        return buff[0:bufflen].decode('utf-8')

    async def registerLogCallback(self, callback: YMicroPythonLogCallback) -> int:
        """
        Registers a device log callback function. This callback will be called each time
        microPython sends a new log message.

        @param callback : the callback function to invoke, or a None pointer.
                The callback function should take two arguments:
                the module object that emitted the log message,
                and the character string containing the log.
                On failure, throws an exception or returns a negative error code.
        """
        serial: str

        serial = await self.get_serialNumber()
        if serial == YAPI.INVALID_STRING:
            return YAPI.DEVICE_NOT_FOUND
        self._logCallback = callback
        self._isFirstCb = True
        if callback:
            await self.registerValueCallback(yInternalEventCallback)
        else:
            await self.registerValueCallback(None)
        return 0

    def get_logCallback(self) -> YMicroPythonLogCallback:
        return self._logCallback

    async def _internalEventHandler(self, cbVal: str) -> int:
        cbPos: int
        cbDPos: int
        url: str
        content: xarray
        endPos: int
        lenLen: int
        lenStr: str
        msgPos: int
        msgEnd: int
        logMsg: str
        # detect possible power cycle of the reader to clear event pointer
        cbPos = int(cbVal[1: 1 + len(cbVal)-1], 16)
        cbDPos = ((cbPos - self._prevCbPos) & 0xfffff)
        self._prevCbPos = cbPos
        if cbDPos > 65536:
            self._logPos = 0
        if not self._logCallback:
            return YAPI.SUCCESS
        if self._isFirstCb:
            # use first emulated value callback caused by registerValueCallback:
            # to retrieve current logs position
            self._logPos = 0
            self._prevPartialLog = ""
            url = "mpy.txt"
        else:
            # load all messages since previous call
            url = "mpy.txt?pos=%d" % self._logPos

        content = await self._download(url)
        # look for new position indicator at end of logs
        endPos = len(content) - 1
        while (endPos >= 0) and(content[endPos] != 64):
            endPos = endPos - 1
        if not (endPos > 0):
            self._throw(YAPI.IO_ERROR, "fail to download MicroPython logs")
            return YAPI.IO_ERROR
        lenLen = len(content) - endPos - 1
        lenStr = content[endPos + 1:endPos + 1+lenLen].decode('utf-8')
        # update processed event position pointer
        self._logPos = YAPI._atoi(lenStr)
        if self._isFirstCb:
            # don't generate callbacks log messages before call to registerLogCallback
            self._isFirstCb = False
            return YAPI.SUCCESS
        endPos = endPos - 1
        if not (content[endPos] == 10):
            self._throw(YAPI.IO_ERROR, "fail to download MicroPython logs")
            return YAPI.IO_ERROR
        if endPos == 0:
            return YAPI.SUCCESS
        # now generate callbacks for each complete log line
        msgPos = 0
        msgEnd = 0
        while (msgEnd < endPos) and(content[msgEnd] != 10):
            msgEnd = msgEnd + 1
        logMsg = content[msgPos:msgEnd].decode('utf-8')
        logMsg = "%s%s" % (self._prevPartialLog, logMsg)
        if msgEnd < endPos:
            if self._logCallback:
                try:
                    retval = self._logCallback(self, logMsg)
                    if retval is not None: await retval
                # noinspection PyBroadException
                except Exception as e:
                    print('Exception in %s.logCallback:' % type(self).__name__, type(e).__name__, e)
        else:
            self._prevPartialLog = logMsg
        while msgEnd < endPos:
            msgPos = msgEnd + 1
            msgEnd = msgPos
            while (msgEnd < endPos) and(content[msgEnd] != 10):
                msgEnd = msgEnd + 1
            logMsg = content[msgPos:msgEnd].decode('utf-8')
            if msgEnd < endPos:
                if self._logCallback:
                    try:
                        retval = self._logCallback(self, logMsg)
                        if retval is not None: await retval
                    # noinspection PyBroadException
                    except Exception as e:
                        print('Exception in %s.logCallback:' % type(self).__name__, type(e).__name__, e)
            else:
                self._prevPartialLog = logMsg
        return YAPI.SUCCESS

    # --- (end of generated code: YMicroPython implementation)

