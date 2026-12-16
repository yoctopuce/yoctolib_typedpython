# -*- coding: utf-8 -*-
# ********************************************************************
#
#  $Id: yocto_display_aio.py version 2.1.17561 (build 77561) $
#
#  Implements the asyncio YDisplay API for Display functions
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
Yoctopuce library: Asyncio implementation of YDisplay and YDisplayLayer
version: PATCH_WITH_VERSION
requires: yocto_api_aio
provides: YDisplay YDisplayLayer
"""
from __future__ import annotations

import sys

# On MicroPython, code below will be wiped out at compile time
if sys.implementation.name != "micropython":
    # In CPython, enable edit-time type checking, including Final declaration
    from typing import Union, Final, Any
    from collections.abc import Callable, Awaitable
    from enum import IntEnum
    from .yocto_api_aio import _IS_MICROPYTHON
else:
    # In our micropython VM, common generic types are global built-ins
    # Others such as TypeVar should be avoided when using micropython,
    # as they produce overhead in runtime code
    # Final is translated into const() expressions before compilation
    _IS_MICROPYTHON: Final[bool] = True # noqa

from .yocto_api_aio import (
    YAPIContext, YAPI, YAPI_Exception, YRefParam, YFunction, HwId, hwid2str,
    xarray, xbytearray, xStringIO
)


# noinspection PyProtectedMember
class YDisplayLayer:
    """
    Each DisplayLayer represents an image layer containing objects
    to display (bitmaps, text, etc.). The content is displayed only when
    the layer is active on the screen (and not masked by other
    overlapping layers).

    """

    # --- (end of generated code: YDisplayLayer class start)

    # --- (generated code: YDisplayLayer attributes declaration)
    _cmdbuff: str
    _hidden: bool
    _polyPrevX: int
    _polyPrevY: int
    # --- (end of generated code: YDisplayLayer attributes declaration)

    if not _IS_MICROPYTHON:
        # --- (generated code: YDisplayLayer return codes)
        NO_INK: Final[int] = -1
        BG_INK: Final[int] = -2
        FG_INK: Final[int] = -3
        class ALIGN(IntEnum):
            TOP_LEFT = 0
            CENTER_LEFT = 1
            BASELINE_LEFT = 2
            BOTTOM_LEFT = 3
            TOP_CENTER = 4
            CENTER = 5
            BASELINE_CENTER = 6
            BOTTOM_CENTER = 7
            TOP_DECIMAL = 8
            CENTER_DECIMAL = 9
            BASELINE_DECIMAL = 10
            BOTTOM_DECIMAL = 11
            TOP_RIGHT = 12
            CENTER_RIGHT = 13
            BASELINE_RIGHT = 14
            BOTTOM_RIGHT = 15

        class QRMODE(IntEnum):
            UPCASE_ECCL = 0
            UPCASE_ECCM = 1
            UPCASE_ECCQ = 2
            UPCASE_ECCH = 3
            BYTES_ECCL = 4
            BYTES_ECCM = 5
            BYTES_ECCQ = 6
            BYTES_ECCH = 7

        # --- (end of generated code: YDisplayLayer return codes)

    def __init__(self, parent, layerId):
        self._display = parent
        self._id = int(layerId)
        # --- (generated code: YDisplayLayer constructor)
        self._cmdbuff = ""
        self._hidden = False
        self._polyPrevX = 0
        self._polyPrevY = 0
        # --- (end of generated code: YDisplayLayer constructor)

    # --- (generated code: YDisplayLayer implementation)
    def must_be_flushed(self) -> bool:
        return len(self._cmdbuff) > 0

    def resetHiddenFlag(self) -> int:
        self._hidden = False
        return YAPI.SUCCESS

    async def flush_now(self) -> int:
        res: int
        res = YAPI.SUCCESS
        if len(self._cmdbuff) > 0:
            res = await self._display.sendCommand(self._cmdbuff)
            self._cmdbuff = ""
        return res

    async def command_push(self, cmd: str) -> int:
        res: int
        res = YAPI.SUCCESS
        if len(self._cmdbuff) + len(cmd) >= 64:
            # force flush before, to prevent overflow
            await self.flush_now()
        if len(self._cmdbuff) == 0:
            # always prepend layer ID first
            self._cmdbuff = str(self._id)
        self._cmdbuff = self._cmdbuff + cmd
        return res

    async def command_flush(self, cmd: str) -> int:
        res: int

        res = await self.command_push(cmd)
        if self._hidden:
            return res
        if self._display.isFrozen():
            return res
        return await self.flush_now()

    async def reset(self) -> int:
        """
        Reverts the layer to its initial state (fully transparent, default settings).
        Reinitializes the drawing pointer to the upper left position,
        and selects the most visible pen color. If you only want to erase the layer
        content, use the method clear() instead.

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        self._hidden = False
        return await self.command_flush("X")

    async def clear(self) -> int:
        """
        Erases the whole content of the layer (makes it fully transparent).
        This method does not change any other attribute of the layer.
        To reinitialize the layer attributes to defaults settings, use the method
        reset() instead.

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        return await self.command_flush("x")

    async def selectColorPen(self, color: int) -> int:
        """
        Selects the color to be used for all subsequent drawing functions,
        for filling as well as for line and text drawing.
        To select a different fill and outline color, use
        selectFillColor and selectLineColor.
        The pen color is provided as an RGB value.
        For grayscale or monochrome displays, the value is
        automatically converted to the proper range.

        @param color : the desired pen color, as a 24-bit RGB value

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        return await self.command_push("c%06x" % color)

    async def selectGrayPen(self, graylevel: int) -> int:
        """
        Selects the pen gray level for all subsequent drawing functions,
        for filling as well as for line and text drawing.
        To select a different fill and outline color, use
        selectFillColor and selectLineColor.
        The gray level is provided as a number between
        0 (black) and 255 (white, or whichever the lightest color is).
        For monochrome displays (without gray levels), any value
        lower than 128 is rendered as black, and any value equal
        or above to 128 is non-black.

        @param graylevel : the desired gray level, from 0 to 255

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        return await self.command_push("g%d" % graylevel)

    async def selectEraser(self) -> int:
        """
        Selects an eraser instead of a pen for all subsequent drawing functions,
        except for bitmap copy functions. Any point drawn using the eraser
        becomes transparent (as when the layer is empty), showing the other
        layers beneath it.

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        return await self.command_push("e")

    async def selectFillColor(self, color: int) -> int:
        """
        Selects the color to be used for filling rectangular bars,
        discs and polygons. The color is provided as an RGB value.
        For grayscale or monochrome displays, the value is
        automatically converted to the proper range.
        You can also use the constants FG_INK to use the
        default drawing colour, BG_INK to use the default
        background colour, and NO_INK to disable filling.

        @param color : the desired drawing color, as a 24-bit RGB value,
                or one of the constants NO_INK, FG_INK
                or BG_INK

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        r: int
        g: int
        b: int
        if color==-1:
            return await self.command_push("f_")
        if color==-2:
            return await self.command_push("f-")
        if color==-3:
            return await self.command_push("f.")
        r = ((color >> 20) & 15)
        g = ((color >> 12) & 15)
        b = ((color >> 4) & 15)
        return await self.command_push("f%x%x%x" % (r, g, b))

    async def selectLineColor(self, color: int) -> int:
        """
        Selects the color to be used for drawing the outline of rectangular
        bars, discs and polygons, as well as for drawing lines and text.
        The color is provided as an RGB value.
        For grayscale or monochrome displays, the value is
        automatically converted to the proper range.
        You can also use the constants FG_INK to use the
        default drawing colour, BG_INK to use the default
        background colour, and NO_INK to disable outline drawing.

        @param color : the desired drawing color, as a 24-bit RGB value,
                or one of the constants NO_INK, FG_INK
                or BG_INK

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        r: int
        g: int
        b: int
        if color==-1:
            return await self.command_push("l_")
        if color==-2:
            return await self.command_push("l-")
        if color==-3:
            return await self.command_push("l*")
        r = ((color >> 20) & 15)
        g = ((color >> 12) & 15)
        b = ((color >> 4) & 15)
        return await self.command_push("l%x%x%x" % (r, g, b))

    async def selectLineWidth(self, width: int) -> int:
        """
        Selects the line width for drawing the outline of rectangular
        bars, discs and polygons, as well as for drawing lines.

        @param width : the desired line width, in pixels

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        return await self.command_push("t%d" % width)

    async def setAntialiasingMode(self, mode: bool) -> int:
        return await self.command_push("a%d" % mode)

    async def drawPixel(self, x: int, y: int) -> int:
        """
        Draws a single pixel at the specified position.

        @param x : the distance from left of layer, in pixels
        @param y : the distance from top of layer, in pixels

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        return await self.command_flush("P%d,%d" % (x, y))

    async def drawRect(self, x1: int, y1: int, x2: int, y2: int) -> int:
        """
        Draws an empty rectangle at a specified position.

        @param x1 : the distance from left of layer to the left border of the rectangle, in pixels
        @param y1 : the distance from top of layer to the top border of the rectangle, in pixels
        @param x2 : the distance from left of layer to the right border of the rectangle, in pixels
        @param y2 : the distance from top of layer to the bottom border of the rectangle, in pixels

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        return await self.command_flush("R%d,%d,%d,%d" % (x1, y1, x2, y2))

    async def drawBar(self, x1: int, y1: int, x2: int, y2: int) -> int:
        """
        Draws a filled rectangular bar at a specified position.

        @param x1 : the distance from left of layer to the left border of the rectangle, in pixels
        @param y1 : the distance from top of layer to the top border of the rectangle, in pixels
        @param x2 : the distance from left of layer to the right border of the rectangle, in pixels
        @param y2 : the distance from top of layer to the bottom border of the rectangle, in pixels

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        return await self.command_flush("B%d,%d,%d,%d" % (x1, y1, x2, y2))

    async def drawCircle(self, x: int, y: int, r: int) -> int:
        """
        Draws an empty circle at a specified position.

        @param x : the distance from left of layer to the center of the circle, in pixels
        @param y : the distance from top of layer to the center of the circle, in pixels
        @param r : the radius of the circle, in pixels

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        return await self.command_flush("C%d,%d,%d" % (x, y, r))

    async def drawDisc(self, x: int, y: int, r: int) -> int:
        """
        Draws a filled disc at a given position.

        @param x : the distance from left of layer to the center of the disc, in pixels
        @param y : the distance from top of layer to the center of the disc, in pixels
        @param r : the radius of the disc, in pixels

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        return await self.command_flush("D%d,%d,%d" % (x, y, r))

    async def selectFont(self, fontname: str) -> int:
        """
        Selects a font to use for the next text drawing functions, by providing the name of the
        font file. You can use a built-in font as well as a font file that you have previously
        uploaded to the device built-in memory. If you experience problems selecting a font
        file, check the device logs for any error message such as missing font file or bad font
        file format.

        @param fontname : the font file name, embedded fonts are 8x8.yfm, Small.yfm, Medium.yfm, Large.yfm
        (not available on Yocto-MiniDisplay).

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        return await self.command_push("&%s%c" % (fontname, 27))

    async def drawText(self, x: int, y: int, anchor: ALIGN, text: str) -> int:
        """
        Draws a text string at the specified position. The point of the text that is aligned
        to the specified pixel position is called the anchor point, and can be chosen among
        several options. Text is rendered from left to right, without implicit wrapping.

        @param x : the distance from left of layer to the text anchor point, in pixels
        @param y : the distance from top of layer to the text anchor point, in pixels
        @param anchor : the text anchor point, chosen among the YDisplayLayer.ALIGN enumeration:
                YDisplayLayer.ALIGN.TOP_LEFT,         YDisplayLayer.ALIGN.CENTER_LEFT,
                YDisplayLayer.ALIGN.BASELINE_LEFT,    YDisplayLayer.ALIGN.BOTTOM_LEFT,
                YDisplayLayer.ALIGN.TOP_CENTER,       YDisplayLayer.ALIGN.CENTER,
                YDisplayLayer.ALIGN.BASELINE_CENTER,  YDisplayLayer.ALIGN.BOTTOM_CENTER,
                YDisplayLayer.ALIGN.TOP_DECIMAL,      YDisplayLayer.ALIGN.CENTER_DECIMAL,
                YDisplayLayer.ALIGN.BASELINE_DECIMAL, YDisplayLayer.ALIGN.BOTTOM_DECIMAL,
                YDisplayLayer.ALIGN.TOP_RIGHT,        YDisplayLayer.ALIGN.CENTER_RIGHT,
                YDisplayLayer.ALIGN.BASELINE_RIGHT,   YDisplayLayer.ALIGN.BOTTOM_RIGHT.
        @param text : the text string to draw

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        textlen: int
        destname: str
        textlen = len(text)
        if textlen > 60:
            if textlen > 1000:
                self._display._throw(YAPI.INVALID_ARGUMENT, "text too large (max 1000 characters)")
                return YAPI.INVALID_ARGUMENT
            await self._display.flushLayers()
            destname = "layer%d:T%d,%d,%d," % (self._id, x, y, anchor)
            return await self._display.upload(destname, xbytearray(text, 'latin-1'))
        return await self.command_flush("T%d,%d,%d,%s%c" % (x, y, anchor, text, 27))

    async def drawImage(self, x: int, y: int, imagename: str) -> int:
        """
        Draws an image previously uploaded to the device filesystem, at the specified position.
        At present time, GIF images are the only supported image format. If you experience
        problems using an image file, check the device logs for any error message such as
        missing image file or bad image file format.

        @param x : the distance from left of layer to the left of the image, in pixels
        @param y : the distance from top of layer to the top of the image, in pixels
        @param imagename : the GIF file name

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        return await self.command_flush("*%d,%d,%s%c" % (x, y, imagename, 27))

    async def drawGIF(self, x: int, y: int, gifimage: xarray) -> int:
        """
        Draws a GIF image provided as a binary buffer at the specified position.
        If the image drawing must be included in an animation sequence, save it
        in the device filesystem first and use drawImage instead.

        @param x : the distance from left of layer to the left of the image, in pixels
        @param y : the distance from top of layer to the top of the image, in pixels
        @param gifimage : a binary object with the content of a GIF file

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        destname: str
        await self._display.flushLayers()
        destname = "layer%d:G,-1@%d,%d" % (self._id, x, y)
        return await self._display.upload(destname, gifimage)

    async def drawQRCode(self, x: int, y: int, mode: QRMODE, zoom: int, text: str) -> int:
        """
        Displays a QR code at the specified position on the layer. You can choose from several
        QR code representation modes, depending on the desired content type (restricted alphabet
        vs. all characters) and the error correction level (ECC level, which can be Low, Medium,
        Quartile, or High). A code with a full character set and a higher error correction level is
        larger than a code with a limited character set and a low error correction level. You can
        precalculate the size of the QR code before displaying it by calling this function with
        a zoom factor of zero.

        @param x : the distance in pixels from the left edge of the layer to the left edge of the QR code
        @param y : the distance in pixels from the top edge of the layer to the top edge of the QR code
        @param mode : the QR code encoding mode, selected from the enumeration YDisplayLayer.QRMODE:
                YDisplayLayer.QRMODE_BYTES_ECCH, YDisplayLayer.QRMODE_BYTES_ECCQ,
                YDisplayLayer.QRMODE_BYTES_ECCM, YDisplayLayer.QRMODE_BYTES_ECCL,
                YDisplayLayer.QRMODE_UPCASE_ECCH, YDisplayLayer.QRMODE_UPCASE_ECCQ,
                YDisplayLayer.QRMODE_UPCASE_ECCM, YDisplayLayer.QRMODE_UPCASE_ECCL.
        @param zoom : the magnification factor, between 0 (not displayed) and 16
                (each point of the QR code is represented by 16x16 pixels on the screen).
        @param text : the text to encode in the QR code

        @return the size of one side of the QR code in pixels if successful.

        On failure, throws an exception or returns a negative error code.
        """
        content: xarray
        contentLen: int
        destname: str
        json: xarray
        qrSize: int
        content = xbytearray(text, 'latin-1')
        contentLen = len(content)
        if zoom == 0:
            # no need to send actual content for computing QR code size
            content = xbytearray(0)
        await self._display.flushLayers()
        destname = "layer%d:Q%d*%d,%d@%d,%d" % (self._id, mode, zoom, contentLen, x, y)
        json = await self._display._uploadEx(destname, content)
        if len(json) == 0:
            self._display._throw(YAPI.IO_ERROR, "failed to receive size")
            return YAPI.IO_ERROR
        qrSize = YAPI._atoi(self._display._json_get_key(json, "size"))
        if qrSize >= 999:
            self._display._throw(YAPI.INVALID_ARGUMENT, "text is too large")
            return YAPI.INVALID_ARGUMENT
        return qrSize

    async def drawBitmap(self, x: int, y: int, w: int, bitmap: xarray, bgcol: int) -> int:
        """
        Draws a bitmap at the specified position. The bitmap is provided as a binary object,
        where each pixel maps to a bit, from left to right and from top to bottom.
        The most significant bit of each byte maps to the leftmost pixel, and the least
        significant bit maps to the rightmost pixel. Bits set to 1 are drawn using the
        layer selected pen color. Bits set to 0 are drawn using the specified background
        color, unless NO_INK (-1) is specified, in which case they are not
        drawn at all (as if transparent).

        @param x : the distance from left of layer to the left of the bitmap, in pixels
        @param y : the distance from top of layer to the top of the bitmap, in pixels
        @param w : the width of the bitmap, in pixels
        @param bitmap : a binary object
        @param bgcol : the RGB background color to use for zero bits, as a 24-bit RGB value,
                or one of the constants NO_INK, FG_INK or BG_INK

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        destname: str
        r: int
        g: int
        b: int
        rgbcol: str
        if (w < 0) or (w > 512):
            self._display._throw(YAPI.INVALID_ARGUMENT, "bitmap width must be in range 1..512")
            return YAPI.INVALID_ARGUMENT
        await self._display.flushLayers()
        if bgcol <= 255:
            if bgcol >= -1:
                # backward-compatible behaviour (gray level)
                rgbcol = "%d" % bgcol
            else:
                # background color or foreground color
                if bgcol <= -3:
                    rgbcol = "#."
                else:
                    rgbcol = "#-"
        else:
            # RGB color
            r = ((bgcol >> 20) & 15)
            g = ((bgcol >> 12) & 15)
            b = ((bgcol >> 4) & 15)
            rgbcol = "#%x%x%x" % (r, g, b)
        destname = "layer%d:%d,%s@%d,%d" % (self._id, w, rgbcol, x, y)
        return await self._display.upload(destname, bitmap)

    async def drawPixmap(self, x: int, y: int, w: int, pixmap: xarray, palette: list[int]) -> int:
        """
        Draws a color pixmap at the specified position. The pixmap is provided as a binary
        object, where each byte maps to one pixel. The 24 bit RGB value corresponding to each
        byte value is defined in the palette provided as extra argument.
        The palette maximal size is 8, and it is recommended to use the smallest possible
        palette size to optimize the size of data to be sent to the display.
        The height of the pixmap is implicitely given by the pixmap buffer size.

        @param x : the distance from left of layer to the left of the pixmap, in pixels
        @param y : the distance from top of layer to the top of the pixmap, in pixels
        @param w : the width of the pixmap, in pixels
        @param pixmap : a binary buffer where each byte maps to one pixel
        @param palette : an array of 24-bit RGB values, defining the color for each byte value in pixmap

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        gifimage: xarray
        gifimage = await self._display.gifEncode(pixmap, palette, w, False)
        return await self.drawGIF(x, y, gifimage)

    async def moveTo(self, x: int, y: int) -> int:
        """
        Moves the drawing pointer of this layer to the specified position.

        @param x : the distance from left of layer, in pixels
        @param y : the distance from top of layer, in pixels

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        return await self.command_push("@%d,%d" % (x, y))

    async def lineTo(self, x: int, y: int) -> int:
        """
        Draws a line from current drawing pointer position to the specified position.
        The specified destination pixel is included in the line. The pointer position
        is then moved to the end point of the line.

        @param x : the distance from left of layer to the end point of the line, in pixels
        @param y : the distance from top of layer to the end point of the line, in pixels

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        return await self.command_flush("-%d,%d" % (x, y))

    async def polygonStart(self, x: int, y: int) -> int:
        """
        Starts drawing a polygon with the first corner at the specified position.

        @param x : the distance from left of layer, in pixels
        @param y : the distance from top of layer, in pixels

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        self._polyPrevX = x
        self._polyPrevY = y
        return await self.command_push("[%d,%d" % (x, y))

    async def polygonAdd(self, x: int, y: int) -> int:
        """
        Adds a point to the currently open polygon, previously opened using
        polygonStart.

        @param x : the distance from left of layer to the new point, in pixels
        @param y : the distance from top of layer to the new point, in pixels

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        dx: int
        dy: int
        dx = x - self._polyPrevX
        dy = y - self._polyPrevY
        self._polyPrevX = x
        self._polyPrevY = y
        return await self.command_flush(";%d,%d" % (dx, dy))

    async def polygonEnd(self) -> int:
        """
        Closes the currently open polygon, fill its content the fill color currently
        selected for the layer, and draw its outline using the selected line color.

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        return await self.command_flush("]")

    async def consoleOut(self, text: str) -> int:
        """
        Outputs a message in the console area, and advances the console pointer accordingly.
        The console pointer position is automatically moved to the beginning
        of the next line when a newline character is met, or when the right margin
        is hit. When the new text to display extends below the lower margin, the
        console area is automatically scrolled up.

        @param text : the message to display

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        textlen: int
        destname: str
        textlen = len(text)
        if textlen > 60:
            if textlen > 1000:
                self._display._throw(YAPI.INVALID_ARGUMENT, "text too large (max 1000 characters)")
                return YAPI.INVALID_ARGUMENT
            await self._display.flushLayers()
            destname = "layer%d:!" % self._id
            return await self._display.upload(destname, xbytearray(text, 'latin-1'))
        return await self.command_flush("!%s%c" % (text, 27))

    async def setConsoleMargins(self, x1: int, y1: int, x2: int, y2: int) -> int:
        """
        Sets up display margins for the consoleOut function.

        @param x1 : the distance from left of layer to the left margin, in pixels
        @param y1 : the distance from top of layer to the top margin, in pixels
        @param x2 : the distance from left of layer to the right margin, in pixels
        @param y2 : the distance from top of layer to the bottom margin, in pixels

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        return await self.command_push("m%d,%d,%d,%d" % (x1, y1, x2, y2))

    async def setConsoleBackground(self, bgcol: int) -> int:
        """
        Sets up the background color used by the clearConsole function and by
        the console scrolling feature.

        @param bgcol : the background gray level to use when scrolling (0 = black,
                255 = white), or -1 for transparent

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        return await self.command_push("b%d" % bgcol)

    async def setConsoleWordWrap(self, wordwrap: bool) -> int:
        """
        Sets up the wrapping behavior used by the consoleOut function.

        @param wordwrap : true to wrap only between words,
                false to wrap on the last column anyway.

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        return await self.command_push("w%d" % wordwrap)

    async def clearConsole(self) -> int:
        """
        Blanks the console area within console margins, and resets the console pointer
        to the upper left corner of the console.

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        return await self.command_flush("^")

    async def setLayerPosition(self, x: int, y: int, scrollTime: int) -> int:
        """
        Sets the position of the layer relative to the display upper left corner.
        When smooth scrolling is used, the display offset of the layer is
        automatically updated during the next milliseconds to animate the move of the layer.

        @param x : the distance from left of display to the upper left corner of the layer
        @param y : the distance from top of display to the upper left corner of the layer
        @param scrollTime : number of milliseconds to use for smooth scrolling, or
                0 if the scrolling should be immediate.

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        return await self.command_flush("#%d,%d,%d" % (x, y, scrollTime))

    async def hide(self) -> int:
        """
        Hides the layer. The state of the layer is preserved but the layer is not displayed
        on the screen until the next call to unhide(). Hiding the layer can positively
        affect the drawing speed, since it postpones the rendering until all operations are
        completed (double-buffering).

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        await self.command_push("h")
        self._hidden = True
        return await self.flush_now()

    async def unhide(self) -> int:
        """
        Shows the layer. Shows the layer again after a hide command.

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        self._hidden = False
        return await self.command_flush("s")

    async def get_display(self) -> YDisplay:
        """
        Gets parent YDisplay. Returns the parent YDisplay object of the current YDisplayLayer.

        @return an YDisplay object
        """
        return self._display

    async def get_displayWidth(self) -> int:
        """
        Returns the display width, in pixels.

        @return an integer corresponding to the display width, in pixels

        On failure, throws an exception or returns YDisplayLayer.DISPLAYWIDTH_INVALID.
        """
        return await self._display.get_displayWidth()

    async def get_displayHeight(self) -> int:
        """
        Returns the display height, in pixels.

        @return an integer corresponding to the display height, in pixels

        On failure, throws an exception or returns YDisplayLayer.DISPLAYHEIGHT_INVALID.
        """
        return await self._display.get_displayHeight()

    async def get_layerWidth(self) -> int:
        """
        Returns the width of the layers to draw on, in pixels.

        @return an integer corresponding to the width of the layers to draw on, in pixels

        On failure, throws an exception or returns YDisplayLayer.LAYERWIDTH_INVALID.
        """
        return await self._display.get_layerWidth()

    async def get_layerHeight(self) -> int:
        """
        Returns the height of the layers to draw on, in pixels.

        @return an integer corresponding to the height of the layers to draw on, in pixels

        On failure, throws an exception or returns YDisplayLayer.LAYERHEIGHT_INVALID.
        """
        return await self._display.get_layerHeight()

    # --- (end of generated code: YDisplayLayer implementation)


# --- (generated code: YDisplayLayer functions)
# --- (end of generated code: YDisplayLayer functions)


# --- (generated code: YDisplay class start)
if not _IS_MICROPYTHON:
    # For CPython, use strongly typed callback types
    try:
        YDisplayValueCallback = Union[Callable[['YDisplay', str], Any], None]
    except TypeError:
        YDisplayValueCallback = Union[Callable, Awaitable]

# noinspection PyProtectedMember
class YDisplay(YFunction):
    """
    The YDisplay class allows to drive Yoctopuce displays.
    Yoctopuce display interface has been designed to easily
    show information and images. The device provides built-in
    multi-layer rendering. Layers can be drawn offline, individually,
    and freely moved on the display. It can also replay recorded
    sequences (animations).

    In order to draw on the screen, you should use the
    display.get_displayLayer method to retrieve the layer(s) on
    which you want to draw, and then use methods defined in
    YDisplayLayer to draw on the layers.

    """
    # --- (end of generated code: YDisplay class start)
    if not _IS_MICROPYTHON:
        # --- (generated code: YDisplay return codes)
        STARTUPSEQ_INVALID: Final[str] = YAPI.INVALID_STRING
        BRIGHTNESS_INVALID: Final[int] = YAPI.INVALID_UINT
        AUTOINVERTDELAY_INVALID: Final[int] = YAPI.INVALID_UINT
        DISPLAYPANEL_INVALID: Final[str] = YAPI.INVALID_STRING
        DISPLAYWIDTH_INVALID: Final[int] = YAPI.INVALID_UINT
        DISPLAYHEIGHT_INVALID: Final[int] = YAPI.INVALID_UINT
        LAYERWIDTH_INVALID: Final[int] = YAPI.INVALID_UINT
        LAYERHEIGHT_INVALID: Final[int] = YAPI.INVALID_UINT
        LAYERCOUNT_INVALID: Final[int] = YAPI.INVALID_UINT
        COMMAND_INVALID: Final[str] = YAPI.INVALID_STRING
        ENABLED_FALSE: Final[int] = 0
        ENABLED_TRUE: Final[int] = 1
        ENABLED_INVALID: Final[int] = -1
        ORIENTATION_LEFT: Final[int] = 0
        ORIENTATION_UP: Final[int] = 1
        ORIENTATION_RIGHT: Final[int] = 2
        ORIENTATION_DOWN: Final[int] = 3
        ORIENTATION_INVALID: Final[int] = -1
        DISPLAYTYPE_MONO: Final[int] = 0
        DISPLAYTYPE_EPAPER_BW: Final[int] = 1
        DISPLAYTYPE_EPAPER_BWR: Final[int] = 2
        DISPLAYTYPE_EPAPER_BWRY: Final[int] = 3
        DISPLAYTYPE_INVALID: Final[int] = -1
        class FASTREFRESH(IntEnum):
            WHENEVER_POSSIBLE = 0
            WHENEVER_SUPPORTED = 1
            NEVER = 2
            INVALID = 3

        class REGENERATE(IntEnum):
            ON_REQUEST_ONLY = 0
            EVERY_DAY = 1
            EVERY_12H = 2
            EVERY_6H = 3
            EVERY_3H = 4
            EVERY_2H = 5
            EVERY_HOUR = 6
            EVERY_30MIN = 7
            EVERY_15MIN = 8
            EVERY_480 = 9
            EVERY_432 = 10
            EVERY_360 = 11
            EVERY_288 = 12
            EVERY_240 = 13
            EVERY_192 = 14
            EVERY_144 = 15
            EVERY_96 = 16
            EVERY_48 = 17
            EVERY_36 = 18
            EVERY_24 = 19
            EVERY_12 = 20
            EVERY_10 = 21
            EVERY_8 = 22
            EVERY_6 = 23
            EVERY_4 = 24
            ALWAYS = 25
            INVALID = 26

        class DISPLAYSTATE(IntEnum):
            FAILURE = 0
            OFF = 1
            POWERING = 2
            IDLE = 3
            REFRESHING = 4
            INVALID = 5

        # --- (end of generated code: YDisplay return codes)
    # --- (generated code: YDisplay attributes declaration)
    _valueCallback: YDisplayValueCallback
    _allDisplayLayers: list[YDisplayLayer]
    _frozenUntil: int
    _recording: bool
    _sequence: str
    # --- (end of generated code: YDisplay attributes declaration)

    def __init__(self, yctx: YAPIContext, func: str):
        super().__init__(yctx, 'Display', func)
        # --- (generated code: YDisplay constructor)
        self._allDisplayLayers = []
        self._frozenUntil = 0
        self._recording = False
        self._sequence = ''
        # --- (end of generated code: YDisplay constructor)
        self._sequence = ""
        self._recording = False

    # --- (generated code: YDisplay implementation)
    @classmethod
    def FindDisplay(cls, func: str) -> YDisplay:
        """
        Retrieves a display for a given identifier.
        The identifier can be specified using several formats:

        - FunctionLogicalName
        - ModuleSerialNumber.FunctionIdentifier
        - ModuleSerialNumber.FunctionLogicalName
        - ModuleLogicalName.FunctionIdentifier
        - ModuleLogicalName.FunctionLogicalName


        This function does not require that the display is online at the time
        it is invoked. The returned object is nevertheless valid.
        Use the method YDisplay.isOnline() to test if the display is
        indeed online at a given time. In case of ambiguity when looking for
        a display by logical name, no error is notified: the first instance
        found is returned. The search is performed first by hardware name,
        then by logical name.

        If a call to this object's is_online() method returns FALSE although
        you are certain that the matching device is plugged, make sure that you did
        call registerHub() at application initialization time.

        @param func : a string that uniquely characterizes the display, for instance
                YD128X32.display.

        @return a YDisplay object allowing you to drive the display.
        """
        return cls.FindDisplayInContext(YAPI, func)

    @classmethod
    def FindDisplayInContext(cls, yctx: YAPIContext, func: str) -> YDisplay:
        """
        Retrieves a display for a given identifier in a YAPI context.
        The identifier can be specified using several formats:

        - FunctionLogicalName
        - ModuleSerialNumber.FunctionIdentifier
        - ModuleSerialNumber.FunctionLogicalName
        - ModuleLogicalName.FunctionIdentifier
        - ModuleLogicalName.FunctionLogicalName


        This function does not require that the display is online at the time
        it is invoked. The returned object is nevertheless valid.
        Use the method YDisplay.isOnline() to test if the display is
        indeed online at a given time. In case of ambiguity when looking for
        a display by logical name, no error is notified: the first instance
        found is returned. The search is performed first by hardware name,
        then by logical name.

        @param yctx : a YAPI context
        @param func : a string that uniquely characterizes the display, for instance
                YD128X32.display.

        @return a YDisplay object allowing you to drive the display.
        """
        obj: Union[YDisplay, None] = yctx._findInCache('Display', func)
        if obj:
            return obj
        return YDisplay(yctx, func)

    @classmethod
    def FirstDisplay(cls) -> Union[YDisplay, None]:
        """
        Starts the enumeration of displays currently accessible.
        Use the method YDisplay.nextDisplay() to iterate on
        next displays.

        @return a pointer to a YDisplay object, corresponding to
                the first display currently online, or a None pointer
                if there are none.
        """
        return cls.FirstDisplayInContext(YAPI)

    @classmethod
    def FirstDisplayInContext(cls, yctx: YAPIContext) -> Union[YDisplay, None]:
        """
        Starts the enumeration of displays currently accessible.
        Use the method YDisplay.nextDisplay() to iterate on
        next displays.

        @param yctx : a YAPI context.

        @return a pointer to a YDisplay object, corresponding to
                the first display currently online, or a None pointer
                if there are none.
        """
        hwid: Union[HwId, None] = yctx._firstHwId('Display')
        if hwid:
            return cls.FindDisplayInContext(yctx, hwid2str(hwid))
        return None

    def nextDisplay(self) -> Union[YDisplay, None]:
        """
        Continues the enumeration of displays started using yFirstDisplay().
        Caution: You can't make any assumption about the returned displays order.
        If you want to find a specific a display, use Display.findDisplay()
        and a hardwareID or a logical name.

        @return a pointer to a YDisplay object, corresponding to
                a display currently online, or a None pointer
                if there are no more displays to enumerate.
        """
        next_hwid: Union[HwId, None] = None
        try:
            next_hwid = self._yapi._nextHwId('Display', self.get_hwId())
        except YAPI_Exception:
            pass
        if next_hwid:
            return self.FindDisplayInContext(self._yapi, hwid2str(next_hwid))
        return None

    async def get_enabled(self) -> int:
        """
        Returns true if the screen is powered, false otherwise.

        @return either YDisplay.ENABLED_FALSE or YDisplay.ENABLED_TRUE, according to true if the screen is
        powered, false otherwise

        On failure, throws an exception or returns YDisplay.ENABLED_INVALID.
        """
        json_val: Union[int, None] = await self._fromCache("enabled")
        if json_val is None:
            return YDisplay.ENABLED_INVALID
        return json_val

    async def set_enabled(self, newval: int) -> int:
        """
        Changes the power state of the display.

        @param newval : either YDisplay.ENABLED_FALSE or YDisplay.ENABLED_TRUE, according to the power
        state of the display

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        rest_val = "1" if newval > 0 else "0"
        return await self._setAttr("enabled", rest_val)

    async def get_startupSeq(self) -> str:
        """
        Returns the name of the sequence to play when the displayed is powered on.

        @return a string corresponding to the name of the sequence to play when the displayed is powered on

        On failure, throws an exception or returns YDisplay.STARTUPSEQ_INVALID.
        """
        json_val: Union[str, None] = await self._fromCache("startupSeq")
        if json_val is None:
            return YDisplay.STARTUPSEQ_INVALID
        return json_val

    async def set_startupSeq(self, newval: str) -> int:
        """
        Changes the name of the sequence to play when the display is powered on.
        Remember to call the saveToFlash() method of the module if the
        modification must be kept.

        @param newval : a string corresponding to the name of the sequence to play when the display is powered on

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        rest_val = newval
        return await self._setAttr("startupSeq", rest_val)

    async def get_brightness(self) -> int:
        """
        Returns the luminosity of the  module informative LEDs (from 0 to 100).

        @return an integer corresponding to the luminosity of the  module informative LEDs (from 0 to 100)

        On failure, throws an exception or returns YDisplay.BRIGHTNESS_INVALID.
        """
        json_val: Union[int, None] = await self._fromCache("brightness")
        if json_val is None:
            return YDisplay.BRIGHTNESS_INVALID
        return json_val

    async def set_brightness(self, newval: int) -> int:
        """
        Changes the brightness of the display. The parameter is a value between 0 and
        100. Remember to call the saveToFlash() method of the module if the
        modification must be kept.

        @param newval : an integer corresponding to the brightness of the display

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        rest_val = str(newval)
        return await self._setAttr("brightness", rest_val)

    async def get_autoInvertDelay(self) -> int:
        """
        Returns the interval between automatic display inversions, or 0 if automatic
        inversion is disabled. Using the automatic inversion mechanism reduces the
        burn-in that occurs on OLED screens over long periods when the same content
        remains displayed on the screen.

        @return an integer corresponding to the interval between automatic display inversions, or 0 if automatic
                inversion is disabled

        On failure, throws an exception or returns YDisplay.AUTOINVERTDELAY_INVALID.
        """
        json_val: Union[int, None] = await self._fromCache("autoInvertDelay")
        if json_val is None:
            return YDisplay.AUTOINVERTDELAY_INVALID
        return json_val

    async def set_autoInvertDelay(self, newval: int) -> int:
        """
        Changes the interval between automatic display inversions.
        The parameter is the number of seconds, or 0 to disable automatic inversion.
        Using the automatic inversion mechanism reduces the burn-in that occurs on OLED
        screens over long periods when the same content remains displayed on the screen.
        Remember to call the saveToFlash() method of the module if the
        modification must be kept.

        @param newval : an integer corresponding to the interval between automatic display inversions

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        rest_val = str(newval)
        return await self._setAttr("autoInvertDelay", rest_val)

    async def get_orientation(self) -> int:
        """
        Returns the currently selected display orientation. The orientation is defined as the side of the
        screen where the
        USB connector (for OLED displays) or the ribbon cable (for ePaper panels) is located when the
        display is up straight.

        @return a value among YDisplay.ORIENTATION_LEFT, YDisplay.ORIENTATION_UP,
        YDisplay.ORIENTATION_RIGHT and YDisplay.ORIENTATION_DOWN corresponding to the currently selected
        display orientation

        On failure, throws an exception or returns YDisplay.ORIENTATION_INVALID.
        """
        json_val: Union[int, None] = await self._fromCache("orientation")
        if json_val is None:
            return YDisplay.ORIENTATION_INVALID
        return json_val

    async def set_orientation(self, newval: int) -> int:
        """
        Changes the display orientation. he orientation is defined as the side of the screen where the
        USB connector (for OLED displays) or the ribbon cable (for ePaper panels) is located when the
        display is up straight. Remember to call the saveToFlash()
        method of the module if the modification must be kept.

        @param newval : a value among YDisplay.ORIENTATION_LEFT, YDisplay.ORIENTATION_UP,
        YDisplay.ORIENTATION_RIGHT and YDisplay.ORIENTATION_DOWN corresponding to the display orientation

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        rest_val = str(newval)
        res = await self._setAttr("orientation", rest_val)
        await self._clearLazyCache()
        return res

    async def get_displayPanel(self) -> str:
        """
        Returns the exact model of the display panel.

        @return a string corresponding to the exact model of the display panel

        On failure, throws an exception or returns YDisplay.DISPLAYPANEL_INVALID.
        """
        json_val: Union[str, None] = await self._fromCache("displayPanel")
        if json_val is None:
            return YDisplay.DISPLAYPANEL_INVALID
        return json_val

    async def set_displayPanel(self, newval: str) -> int:
        """
        Changes the model of display to match the connected display panel.
        Value examples:  "E2_266_KS0_C1" , "E2_290_QS_0F22 , "E2_370_KS_0C1", "E2_417_KS_0D0" etc..
        This function has no effect if the module does not support the selected
        display panel. Remember to call the saveToFlash()
        method of the module if the modification must be kept.

        @param newval : a string corresponding to the model of display to match the connected display panel

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        rest_val = newval
        res = await self._setAttr("displayPanel", rest_val)
        await self._clearLazyCache()
        return res

    async def get_displayWidth(self) -> int:
        """
        Returns the display width, in pixels.

        @return an integer corresponding to the display width, in pixels

        On failure, throws an exception or returns YDisplay.DISPLAYWIDTH_INVALID.
        """
        json_val: Union[int, None] = await self._lazyCache("displayWidth")
        if json_val is None:
            return YDisplay.DISPLAYWIDTH_INVALID
        return json_val

    async def get_displayHeight(self) -> int:
        """
        Returns the display height, in pixels.

        @return an integer corresponding to the display height, in pixels

        On failure, throws an exception or returns YDisplay.DISPLAYHEIGHT_INVALID.
        """
        json_val: Union[int, None] = await self._lazyCache("displayHeight")
        if json_val is None:
            return YDisplay.DISPLAYHEIGHT_INVALID
        return json_val

    async def get_displayType(self) -> int:
        """
        Returns the display type: monochrome OLED, black and white ePaper, color ePaper, and so on.

        @return a value among YDisplay.DISPLAYTYPE_MONO, YDisplay.DISPLAYTYPE_EPAPER_BW,
        YDisplay.DISPLAYTYPE_EPAPER_BWR and YDisplay.DISPLAYTYPE_EPAPER_BWRY corresponding to the display
        type: monochrome OLED, black and white ePaper, color ePaper, and so on

        On failure, throws an exception or returns YDisplay.DISPLAYTYPE_INVALID.
        """
        json_val: Union[int, None] = await self._lazyCache("displayType")
        if json_val is None:
            return YDisplay.DISPLAYTYPE_INVALID
        return json_val

    async def get_layerWidth(self) -> int:
        """
        Returns the width of the layers to draw on, in pixels.

        @return an integer corresponding to the width of the layers to draw on, in pixels

        On failure, throws an exception or returns YDisplay.LAYERWIDTH_INVALID.
        """
        json_val: Union[int, None] = await self._lazyCache("layerWidth")
        if json_val is None:
            return YDisplay.LAYERWIDTH_INVALID
        return json_val

    async def get_layerHeight(self) -> int:
        """
        Returns the height of the layers to draw on, in pixels.

        @return an integer corresponding to the height of the layers to draw on, in pixels

        On failure, throws an exception or returns YDisplay.LAYERHEIGHT_INVALID.
        """
        json_val: Union[int, None] = await self._lazyCache("layerHeight")
        if json_val is None:
            return YDisplay.LAYERHEIGHT_INVALID
        return json_val

    async def get_layerCount(self) -> int:
        """
        Returns the number of available layers to draw on.

        @return an integer corresponding to the number of available layers to draw on

        On failure, throws an exception or returns YDisplay.LAYERCOUNT_INVALID.
        """
        json_val: Union[int, None] = await self._lazyCache("layerCount")
        if json_val is None:
            return YDisplay.LAYERCOUNT_INVALID
        return json_val

    async def get_command(self) -> str:
        json_val: Union[str, None] = await self._fromCache("command")
        if json_val is None:
            return YDisplay.COMMAND_INVALID
        return json_val

    async def set_command(self, newval: str) -> int:
        rest_val = newval
        return await self._setAttr("command", rest_val)

    if not _IS_MICROPYTHON:
        async def registerValueCallback(self, callback: YDisplayValueCallback) -> int:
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

    async def sendCommand(self, cmd: str) -> int:
        if not self._recording:
            return await self.set_command(cmd)
        self._sequence = "%s%s\n" % (self._sequence, cmd)
        return YAPI.SUCCESS

    async def flushLayers(self) -> int:
        for ii_0 in self._allDisplayLayers:
            if ii_0.must_be_flushed():
                await ii_0.flush_now()
        return YAPI.SUCCESS

    def resetHiddenLayerFlags(self) -> int:
        for ii_0 in self._allDisplayLayers:
            ii_0.resetHiddenFlag()
        return YAPI.SUCCESS

    def isFrozen(self) -> bool:
        if self._frozenUntil == 0:
            return False
        if self._frozenUntil <= YAPI.GetTickCount():
            self._frozenUntil = 0
            return False
        return True

    async def get_fastRefreshPolicy(self) -> YDisplay.FASTREFRESH:
        """
        Returns the fast refresh usage policy in use (ePaper displays only).
        This setting is combined with the regenerate policy to determine when the screen
        should be updated using a fast update versus or regenerated using a slower,
        flickering full refresh.

        @return a value among the YDisplay.FASTREFRESH enumeration
                (YDisplay.FASTREFRESH_WHENEVER_POSSIBLE,
                YDisplay.FASTREFRESH_WHENEVER_SUPPORTED,
                YDisplay.FASTREFRESH_NEVER).

        On failure, throws an exception or returns YDisplay.FASTREFRESH_INVALID.
        """
        combined: int
        fmod: int
        combined = await self.get_brightness()
        if combined < 0:
            return YDisplay.FASTREFRESH.INVALID
        fmod = combined // 25
        if fmod >= 2:
            fmod = fmod - 2
        return YDisplay.FASTREFRESH(fmod)

    async def get_regeneratePolicy(self) -> YDisplay.REGENERATE:
        """
        Returns the display regeneration minimal frequency (ePaper displays only).
        This setting is combined with the fast refresh usage policy to determine
        when the screen should be updated using a fast update versus or regenerated
        using a slower, flickering full refresh. To change the display regeneration minimal
        frequency, use methode set_fastRefreshPolicy().

        @return a value among the YDisplay.REGENERATE enumeration
                (YDisplay.REGENERATE_ON_REQUEST_ONLY,
                YDisplay.REGENERATE_EVERY_DAY, YDisplay.REGENERATE_EVERY_12H,
                YDisplay.REGENERATE_EVERY_6H, YDisplay.REGENERATE_EVERY_3H,
                YDisplay.REGENERATE_EVERY_2H, YDisplay.REGENERATE_EVERY_HOUR,
                YDisplay.REGENERATE_EVERY_30MIN, YDisplay.REGENERATE_EVERY_15MIN,
                YDisplay.REGENERATE_EVERY_480, YDisplay.REGENERATE_EVERY_432,
                YDisplay.REGENERATE_EVERY_360, YDisplay.REGENERATE_EVERY_288,
                YDisplay.REGENERATE_EVERY_240, YDisplay.REGENERATE_EVERY_192,
                YDisplay.REGENERATE_EVERY_144, YDisplay.REGENERATE_EVERY_96,
                YDisplay.REGENERATE_EVERY_48, YDisplay.REGENERATE_EVERY_36,
                YDisplay.REGENERATE_EVERY_24, YDisplay.REGENERATE_EVERY_12,
                YDisplay.REGENERATE_EVERY_10, YDisplay.REGENERATE_EVERY_8,
                YDisplay.REGENERATE_EVERY_6, YDisplay.REGENERATE_EVERY_4,
                YDisplay.REGENERATE_ALWAYS).

        On failure, throws an exception or returns YDisplay.REGENERATE_INVALID.
        """
        combined: int
        fval: int
        combined= await self.get_brightness()
        if combined < 0:
            return YDisplay.REGENERATE.INVALID
        if combined >= 100:
            fval = 25
        else:
            fval = (combined % 25)
        return YDisplay.REGENERATE(fval)

    async def set_fastRefreshPolicy(self, fastRefresh: FASTREFRESH, regenerate: REGENERATE) -> int:
        """
        Changes the fast refresh usage policy and display regeneration minimal frequency
        (ePaper displays only). These settings jointly determine when the screen should be
        updated using a fast update versus or regenerated using a slower, flickering full
        refresh.

        @param fastRefresh : a value among the YDisplay.FASTREFRESH enumeration
                (YDisplay.FASTREFRESH_WHENEVER_POSSIBLE,
                YDisplay.FASTREFRESH_WHENEVER_SUPPORTED,
                YDisplay.FASTREFRESH_NEVER),
                corresponding to the policy for using fast refresh.
        @param regenerate : a value among the enumeration YRefFrame.REGENERATE
                (YDisplay.REGENERATE_ON_REQUEST_ONLY,
                YDisplay.REGENERATE_EVERY_DAY, YDisplay.REGENERATE_EVERY_12H,
                YDisplay.REGENERATE_EVERY_6H, YDisplay.REGENERATE_EVERY_3H,
                YDisplay.REGENERATE_EVERY_2H, YDisplay.REGENERATE_EVERY_HOUR,
                YDisplay.REGENERATE_EVERY_30MIN, YDisplay.REGENERATE_EVERY_15MIN,
                YDisplay.REGENERATE_EVERY_480, YDisplay.REGENERATE_EVERY_432,
                YDisplay.REGENERATE_EVERY_360, YDisplay.REGENERATE_EVERY_288,
                YDisplay.REGENERATE_EVERY_240, YDisplay.REGENERATE_EVERY_192,
                YDisplay.REGENERATE_EVERY_144, YDisplay.REGENERATE_EVERY_96,
                YDisplay.REGENERATE_EVERY_48, YDisplay.REGENERATE_EVERY_36,
                YDisplay.REGENERATE_EVERY_24, YDisplay.REGENERATE_EVERY_12,
                YDisplay.REGENERATE_EVERY_10, YDisplay.REGENERATE_EVERY_8,
                YDisplay.REGENERATE_EVERY_6, YDisplay.REGENERATE_EVERY_4,
                YDisplay.REGENERATE_ALWAYS),
                corresponding to the display minimal regeneration frequency.

        Remember to call the saveToFlash()
        method of the module if the modification must be kept.

        On failure, throws an exception or returns a negative error code.
        """
        combined: int
        fmod: int
        fval: int
        fmod = fastRefresh
        fval = regenerate
        if (fval == 25) or (fmod == 2):
            combined = 100
        else:
            combined = 50 + fmod * 25 + fval
        return await self.set_brightness(combined)

    async def resetAll(self) -> int:
        """
        Clears the display screen and resets all display layers to their default state.
        Using this function in a sequence will kill the sequence play-back. Do not use that
        function to reset the display at sequence start-up.

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        await self.flushLayers()
        self.resetHiddenLayerFlags()
        return await self.sendCommand("Z")

    async def regenerateDisplay(self) -> int:
        """
        Forces an ePaper screen to perform a regenerative update using the slow
        update method. Periodic use of the slow method (total panel update with
        multiple inversions) prevents ghosting effects and improves contrast.

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        return await self.sendCommand("z")

    async def get_ePaperState(self, errmsg: Union[YRefParam, None]) -> YDisplay.DISPLAYSTATE:
        """
        Returns the current state of an ePaper display, specifically to
        determine whether an update is in progress or whether a
        configuration issue has been detected. If a display configuration
        error has been detected, the error message can be retrieved.

        @param errmsg : a string passed by reference to receive the error message.

        @return a value among the enumeration YDisplay.DISPLAYSTATE
                (YDisplay.DISPLAYSTATE.FAILURE, YDisplay.DISPLAYSTATE.OFF,
                YDisplay.DISPLAYSTATE.POWERING, YDisplay.DISPLAYSTATE.IDLE,
                YDisplay.DISPLAYSTATE.REFRESHING)
                corresponding to the current display state.
        """
        json: xarray
        dispError: str
        dispState: int

        if await self.get_displayType() == YDisplay.DISPLAYTYPE_MONO:
            errmsg.value = "Not an ePaper display"
            return YDisplay.DISPLAYSTATE(0)
        json = await self._download("disp.json")
        if len(json) == 0:
            errmsg.value = self.get_errorMessage()
            return YDisplay.DISPLAYSTATE(0)
        else:
            dispError = self._json_get_string(self._get_json_path(json, "err"))
            errmsg.value = dispError
            if len(dispError) > 0:
                return YDisplay.DISPLAYSTATE(0)
            dispState = YAPI._atoi(self._json_get_key(json, "state"))
            if dispState > 10:
                return YDisplay.DISPLAYSTATE(4)
            if dispState == 10:
                return YDisplay.DISPLAYSTATE(3)
            if dispState > 0:
                return YDisplay.DISPLAYSTATE(2)
        return YDisplay.DISPLAYSTATE(1)

    async def postponeRefresh(self, duration: int) -> int:
        """
        Disables screen refresh for a short period of time. The combination of
        postponeRefresh and triggerRefresh can be used as an
        alternative to double-buffering to avoid flickering during display updates.

        @param duration : duration of deactivation in milliseconds (max. 30 seconds)

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        self._frozenUntil = YAPI.GetTickCount() + duration
        return await self.sendCommand("H%d" % duration)

    async def triggerRefresh(self) -> int:
        """
        Triggers an immediate screen refresh. The combination of
        postponeRefresh and triggerRefresh can be used as an
        alternative to double-buffering to avoid flickering during display updates.

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        self._frozenUntil = 0
        await self.flushLayers()
        return await self.sendCommand("H0")

    async def fade(self, brightness: int, duration: int) -> int:
        """
        Smoothly changes the brightness of the screen to produce a fade-in or fade-out
        effect.

        @param brightness : the new screen brightness
        @param duration : duration of the brightness transition, in milliseconds.

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        await self.flushLayers()
        return await self.sendCommand("+%d,%d" % (brightness, duration))

    async def newSequence(self) -> int:
        """
        Starts to record all display commands into a sequence, for later replay.
        The name used to store the sequence is specified when calling
        saveSequence(), once the recording is complete.

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        await self.flushLayers()
        self._sequence = ""
        self._recording = True
        return YAPI.SUCCESS

    async def saveSequence(self, sequenceName: str) -> int:
        """
        Stops recording display commands and saves the sequence into the specified
        file on the display internal memory. The sequence can be later replayed
        using playSequence().

        @param sequenceName : the name of the newly created sequence

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        await self.flushLayers()
        self._recording = False
        await self._upload(sequenceName, xbytearray(self._sequence, 'latin-1'))
        # //We need to use YPRINTF("") for Objective-C
        self._sequence = ""
        return YAPI.SUCCESS

    async def playSequence(self, sequenceName: str) -> int:
        """
        Replays a display sequence previously recorded using
        newSequence() and saveSequence().

        @param sequenceName : the name of the newly created sequence

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        await self.flushLayers()
        return await self.sendCommand("S%s" % sequenceName)

    async def pauseSequence(self, delay_ms: int) -> int:
        """
        Waits for a specified delay (in milliseconds) before playing next
        commands in current sequence. This method can be used while
        recording a display sequence, to insert a timed wait in the sequence
        (without any immediate effect). It can also be used dynamically while
        playing a pre-recorded sequence, to suspend or resume the execution of
        the sequence. To cancel a delay, call the same method with a zero delay.

        @param delay_ms : the duration to wait, in milliseconds

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        await self.flushLayers()
        return await self.sendCommand("W%d" % delay_ms)

    async def stopSequence(self) -> int:
        """
        Stops immediately any ongoing sequence replay.
        The display is left as is.

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        await self.flushLayers()
        return await self.sendCommand("S")

    async def upload(self, pathname: str, content: xarray) -> int:
        """
        Uploads an arbitrary file (for instance a GIF file) to the display, to the
        specified full path name. If a file already exists with the same path name,
        its content is overwritten.

        @param pathname : path and name of the new file to create
        @param content : binary buffer with the content to set

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        await self.flushLayers()
        return await self._upload(pathname, content)

    async def copyLayerContent(self, srcLayerId: int, dstLayerId: int) -> int:
        """
        Copies the whole content of a layer to another layer. The color and transparency
        of all the pixels from the destination layer are set to match the source pixels.
        This method only affects the displayed content, but does not change any
        property of the layer object.
        Note that layer 0 has no transparency support (it is always completely opaque).

        @param srcLayerId : the identifier of the source layer (a number in range 0..layerCount-1)
        @param dstLayerId : the identifier of the destination layer (a number in range 0..layerCount-1)

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        await self.flushLayers()
        return await self.sendCommand("o%d,%d" % (srcLayerId, dstLayerId))

    async def swapLayerContent(self, layerIdA: int, layerIdB: int) -> int:
        """
        Swaps the whole content of two layers. The color and transparency of all the pixels from
        the two layers are swapped. This method only affects the displayed content, but does
        not change any property of the layer objects. In particular, the visibility of each
        layer stays unchanged. When used between one hidden layer and a visible layer,
        this method makes it possible to easily implement double-buffering.
        Note that layer 0 has no transparency support (it is always completely opaque).

        @param layerIdA : the first layer (a number in range 0..layerCount-1)
        @param layerIdB : the second layer (a number in range 0..layerCount-1)

        @return YAPI.SUCCESS if the call succeeds.

        On failure, throws an exception or returns a negative error code.
        """
        await self.flushLayers()
        return await self.sendCommand("E%d,%d" % (layerIdA, layerIdB))

    async def get_displayLayer(self, layerId: int) -> Union[YDisplayLayer, None]:
        """
        Returns a YDisplayLayer object that can be used to draw on the specified
        layer. The content is displayed only when the layer is active on the
        screen (and not masked by other overlapping layers).

        @param layerId : the identifier of the layer (a number in range 0..layerCount-1)

        @return an YDisplayLayer object

        On failure, throws an exception or returns None.
        """
        layercount: int
        idx: int
        layercount = await self.get_layerCount()
        if not ((layerId >= 0) and(layerId < layercount)):
            self._throw(YAPI.INVALID_ARGUMENT, "invalid DisplayLayer index")
            return None
        if len(self._allDisplayLayers) == 0:
            idx = 0
            while idx < layercount:
                self._allDisplayLayers.append(YDisplayLayer(self, idx))
                idx = idx + 1
        return self._allDisplayLayers[layerId]

    async def readDisplay(self, palette: list[int]) -> xarray:
        """
        Returns a color image with the current content of the display.
        The image is returned as a binary object, where each byte represents a pixel,
        from left to right and from top to bottom. The palette used to map byte
        values to RGB colors is filled into the list provided as argument.
        In all cases, the first palette entry (value 0) corresponds to the
        screen default background color.
        The image dimensions are given by the display width and height.

        @param palette : a list to be filled with the image palette

        @return a binary object if the call succeeds.

        On failure, throws an exception or returns an empty binary object.
        """
        zipmap: xarray
        zipsize: int
        zipwidth: int
        zipheight: int
        ziprotate: int
        zipcolors: int
        zipcol: int
        zipbits: int
        zipmask: int
        srcpos: int
        endrun: int
        srcpat: int
        srcbit: int
        srcval: int
        srcx: int
        srcy: int
        srci: int
        pixmap: xarray
        pixcount: int
        pixval: int
        pixpos: int
        rotmap: xarray
        pixmap = xbytearray(0)
        # Check if the display firmware has autoInvertDelay and pixels.bin support

        if await self.get_autoInvertDelay() < 0:
            # Old firmware, use uncompressed GIF output to rebuild pixmap
            zipmap = await self._download("display.gif")
            zipsize = len(zipmap)
            if zipsize == 0:
                return pixmap
            if not (zipsize >= 32):
                self._throw(YAPI.IO_ERROR, "not a GIF image")
                return pixmap
            if not ((zipmap[0] == 71) and(zipmap[2] == 70)):
                self._throw(YAPI.INVALID_ARGUMENT, "not a GIF image")
                return pixmap
            zipwidth = zipmap[6] + 256 * zipmap[7]
            zipheight = zipmap[8] + 256 * zipmap[9]
            del palette[:]
            zipcol = zipmap[13] * 65536 + zipmap[14] * 256 + zipmap[15]
            palette.append(zipcol)
            zipcol = zipmap[16] * 65536 + zipmap[17] * 256 + zipmap[18]
            palette.append(zipcol)
            pixcount = zipwidth * zipheight
            pixmap = xbytearray(pixcount)
            pixpos = 0
            srcpos = 30
            zipsize = zipsize - 2
            while srcpos < zipsize:
                # load next run size
                endrun = srcpos + 1 + zipmap[srcpos]
                srcpos = srcpos + 1
                while srcpos < endrun:
                    srcval = zipmap[srcpos]
                    srcpos = srcpos + 1
                    srcbit = 8
                    while srcbit != 0:
                        if srcbit < 3:
                            srcval = srcval + (zipmap[srcpos] << srcbit)
                            srcpos = srcpos + 1
                        pixval = (srcval & 7)
                        srcval = (srcval >> 3)
                        if not ((pixval > 1) and(pixval != 4)):
                            self._throw(YAPI.INVALID_ARGUMENT, "unexpected encoding")
                            return pixmap
                        pixmap[pixpos] = pixval
                        pixpos = pixpos + 1
                        srcbit = srcbit - 3
            return pixmap
        # New firmware, use compressed pixels.bin
        zipmap = await self._download("pixels.bin")
        zipsize = len(zipmap)
        if zipsize == 0:
            return pixmap
        if not (zipsize >= 16):
            self._throw(YAPI.IO_ERROR, "not a pixmap")
            return pixmap
        if not ((zipmap[0] == 80) and(zipmap[2] == 88)):
            self._throw(YAPI.INVALID_ARGUMENT, "not a pixmap")
            return pixmap
        zipwidth = zipmap[4] + 256 * zipmap[5]
        zipheight = zipmap[6] + 256 * zipmap[7]
        ziprotate = zipmap[8]
        zipcolors = zipmap[9]
        del palette[:]
        srcpos = 10
        srci = 0
        while srci < zipcolors:
            zipcol = zipmap[srcpos] * 65536 + zipmap[srcpos+1] * 256 + zipmap[srcpos+2]
            palette.append(zipcol)
            srcpos = srcpos + 3
            srci = srci + 1
        zipbits = 1
        while (1 << zipbits) < zipcolors:
            zipbits = zipbits + 1
        zipmask = (1 << zipbits) - 1

        pixcount = zipwidth * zipheight
        pixmap = xbytearray(pixcount)
        srcx = 0
        srcy = 0
        srcval = 0
        while srcpos < zipsize:
            # load next compression pattern byte
            srcpat = zipmap[srcpos]
            srcpos = srcpos + 1
            srcbit = 7
            while srcbit >= 0:
                # get next bitmap byte
                if (srcpat & 128) != 0:
                    srcval = zipmap[srcpos]
                    srcpos = srcpos + 1
                    if zipbits > 1:
                        srcval = (srcval << 8) + zipmap[srcpos]
                        srcpos = srcpos + 1
                srcpat = (srcpat << 1)
                pixpos = srcy * zipwidth + srcx
                # produce 8 pixels
                srci = 7 * zipbits
                while srci >= 0:
                    pixval = ((srcval >> srci) & zipmask)
                    pixmap[pixpos] = pixval
                    pixpos = pixpos + 1
                    srci = srci - zipbits
                srcy = srcy + 1
                if srcy >= zipheight:
                    srcy = 0
                    srcx = srcx + 8
                    # drop last bytes if image is not a multiple of 8
                    if srcx >= zipwidth:
                        srcbit = 0
                srcbit = srcbit - 1
        # rotate pixmap to match display orientation
        if ziprotate == 0:
            return pixmap
        if (ziprotate & 2) != 0:
            # rotate buffer 180 degrees by swapping pixels
            srcpos = 0
            pixpos = pixcount - 1
            while srcpos < pixpos:
                pixval = pixmap[srcpos]
                pixmap[srcpos] = pixmap[pixpos]
                pixmap[pixpos] = pixval
                srcpos = srcpos + 1
                pixpos = pixpos - 1
        if (ziprotate & 1) == 0:
            return pixmap
        # rotate 90 ccw: first pixel is bottom left
        rotmap = xbytearray(pixcount)
        srcx = 0
        srcy = zipwidth - 1
        srcpos = 0
        while srcpos < pixcount:
            pixval = pixmap[srcpos]
            pixpos = srcy * zipheight + srcx
            rotmap[pixpos] = pixval
            srcy = srcy - 1
            if srcy < 0:
                srcx = srcx + 1
                srcy = zipwidth - 1
            srcpos = srcpos + 1
        return rotmap

    async def gifEncode(self, pixmap: xarray, palette: list[int], w: int, shortHdr: bool) -> xarray:
        minCodeSize: int
        LZW_CLRCODE: int
        LZW_ENDCODE: int
        LZW_1STCODE: int
        codeSize: int
        maxCode: int
        codes: list[int] = []
        nCodes: int
        pixmapSize: int
        dataStream: xarray
        blockStart: int
        blockEnd: int
        prevCode: int
        pixPos: int
        wrBits: int
        wrBitCnt: int
        outPos: int
        nextVal: int
        i: int
        hdrSize: int
        res: xarray
        h: int

        if len(palette) > 8:
            self._throw(YAPI.INVALID_ARGUMENT, "Palette should have no more than 8 colors")
            res = xbytearray(0)
            return res
        if len(palette) <= 4:
            minCodeSize = 2
        else:
            minCodeSize = 3
        LZW_CLRCODE = (1 << minCodeSize)
        LZW_ENDCODE = LZW_CLRCODE + 1
        LZW_1STCODE = LZW_ENDCODE + 1
        codeSize = minCodeSize + 1
        maxCode = (1 << codeSize) - 1 - LZW_1STCODE
        del codes[:]
        nCodes = 0
        pixmapSize = len(pixmap)
        dataStream = xbytearray((2 * pixmapSize) // 3 + 8)
        outPos = 0
        wrBits = LZW_CLRCODE
        wrBitCnt = 3
        # prefetch first byte
        prevCode = pixmap[0]
        pixPos = 1
        while pixPos < pixmapSize + 3:
            blockStart = outPos
            outPos = blockStart + 1
            blockEnd = blockStart + 256
            # flush any carry-over output byte from previous data sub-block
            while wrBitCnt >= 8:
                dataStream[outPos] = (wrBits & 0xff)
                outPos = outPos + 1
                wrBits = (wrBits >> 8)
                wrBitCnt = wrBitCnt - 8
            while (outPos < blockEnd) and(pixPos < pixmapSize):
                # search for an existing code matching the running input segment
                # printf("[%d] ", rdBits >> 12)
                nextVal = (prevCode | (pixmap[pixPos] << 12))
                pixPos = pixPos + 1
                if prevCode < LZW_1STCODE:
                    i = 0
                else:
                    i = prevCode - LZW_ENDCODE
                while (i < nCodes) and(codes[i] != nextVal):
                    i = i + 1
                if i >= nCodes:
                    # not found, emit prevCode and create new code
                    wrBits = (wrBits | (prevCode << wrBitCnt))
                    wrBitCnt = wrBitCnt + codeSize
                    if nCodes <= maxCode:
                        # //fprintf(stderr, "#%d: #%d + %d\n", nextCode, nextVal & 63, nextVal >> 6)
                        codes.append(nextVal)
                        nCodes = nCodes + 1
                    else:
                        codeSize = codeSize + 1
                        if codeSize <= 12:
                            # //fprintf(stderr, "#%d: #%d + %d\n", nextCode, nextVal & 63, nextVal >> 6)
                            codes.append(nextVal)
                            nCodes = nCodes + 1
                        else:
                            wrBits = (wrBits | (LZW_CLRCODE << wrBitCnt))
                            wrBitCnt = wrBitCnt + codeSize
                            del codes[:]
                            nCodes = 0
                            codeSize = minCodeSize + 1
                        maxCode = (1 << codeSize) - 1 - LZW_1STCODE
                    # flush one (or two) codes to output stream
                    while (wrBitCnt >= 8) and(outPos < blockEnd):
                        dataStream[outPos] = (wrBits & 0xff)
                        outPos = outPos + 1
                        wrBits = (wrBits >> 8)
                        wrBitCnt = wrBitCnt - 8
                    prevCode = (nextVal >> 12)
                else:
                    prevCode = i + LZW_1STCODE
            if pixPos >= pixmapSize:
                if (outPos < blockEnd) and (pixPos == pixmapSize):
                    # append code for last run
                    wrBits = (wrBits | (prevCode << wrBitCnt))
                    wrBitCnt = wrBitCnt + codeSize
                    while (wrBitCnt >= 8) and(outPos < blockEnd):
                        dataStream[outPos] = (wrBits & 0xff)
                        outPos = outPos + 1
                        wrBits = (wrBits >> 8)
                        wrBitCnt = wrBitCnt - 8
                    pixPos = pixPos + 1
                if (outPos < blockEnd) and (pixPos == pixmapSize + 1):
                    # append end code
                    wrBits = (wrBits | (LZW_ENDCODE << wrBitCnt))
                    wrBitCnt = wrBitCnt + codeSize
                    while (wrBitCnt >= 8) and(outPos < blockEnd):
                        dataStream[outPos] = (wrBits & 0xff)
                        outPos = outPos + 1
                        wrBits = (wrBits >> 8)
                        wrBitCnt = wrBitCnt - 8
                    pixPos = pixPos + 1
                if (outPos < blockEnd) and (pixPos == pixmapSize + 2):
                    # flush last 0-7 bits
                    if wrBitCnt > 0:
                        dataStream[outPos] = (wrBits & 0xff)
                        outPos = outPos + 1
                        wrBitCnt = 0
                    pixPos = pixPos + 1
            dataStream[blockStart] = outPos - (blockStart + 1)
        blockEnd = outPos
        # Now write final buffer
        hdrSize = 24 + LZW_CLRCODE * 3
        res = xbytearray(hdrSize + outPos + 2)
        # GIF89a header
        res[0x00] = 0x47
        res[0x01] = 0x49
        res[0x02] = 0x46
        res[0x03] = 0x38
        res[0x04] = 0x39
        res[0x05] = 0x61
        # Logical screen descriptor
        h = len(pixmap) // w
        res[0x06] = (w & 0xff)
        res[0x07] = (w >> 8)
        res[0x08] = (h & 0xff)
        res[0x09] = (h >> 8)
        res[0x0a] = 0xf0 + minCodeSize - 1
        res[0x0b] = 0
        res[0x0c] = 0
        # Palette
        outPos = 0x0d
        i = 0
        while i < LZW_CLRCODE:
            if i < len(palette):
                wrBits = palette[i]
                res[outPos] = ((wrBits >> 16) & 0xff)
                res[outPos + 1] = ((wrBits >> 8) & 0xff)
                res[outPos + 2] = (wrBits & 0xff)
            outPos = outPos + 3
            i = i + 1
        # Image descriptor
        res[outPos] = 0x2c
        res[outPos + 5] = (w & 0xff)
        res[outPos + 6] = (w >> 8)
        res[outPos + 7] = (h & 0xff)
        res[outPos + 8] = (h >> 8)
        outPos = outPos + 10
        # Prepare to append Image data
        res[outPos] = minCodeSize
        i = 0
        while i < blockEnd:
            outPos = outPos + 1
            res[outPos] = dataStream[i]
            i = i + 1
        # Append zero-block and trailer
        outPos = outPos + 1
        res[outPos] = 0
        outPos = outPos + 1
        res[outPos] = 0x3b
        return res

    # --- (end of generated code: YDisplay implementation)
