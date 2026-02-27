import ctypes
from ctypes import *
_sldll = ctypes.WinDLL("C:\\Signaloc DLL\\Signaloc_DLL64.dll")

#function calls in the DLL
sl_version        = _sldll.Signaloc_Ver                   #void Signaloc_Ver (char *version);
sl_init           = _sldll.Signaloc_Init                  #int Signaloc_Init (int nComPortHLIA,int *nDeviceID);
sl_close_com      = _sldll.Signaloc_Close                 #void Signaloc_Close (int nDeviceID);
sl_get_dc         = _sldll.Signaloc_GetDC                 #int Signaloc_GetDC (int nDeviceID, double *dDC);
sl_prepare        = _sldll.Signaloc_Prepare               #int Signaloc_Prepare(int nDeviceID, int nGainIndex, int nFilterIndex, int nREF);
sl_calibration    = _sldll.Signaloc_Calibration           #int Signaloc_Calibration(int nDeviceID);
sl_set_referance  = _sldll.Signaloc_SetREF                #int Signaloc_SetREF(int nDeviceID, int nREF);
sl_SetAutoPhase   = _sldll.Signaloc_SetAutoPhase          #int Signaloc_SetAutoPhase(int nDeviceID);
sl_ClearAutoPhase = _sldll.Signaloc_ClearAutoPhase        #int Signaloc_ClearAutoPhase(int nDeviceID);
sl_SetPhaseAngle  = _sldll.Signaloc_SetPhaseAngle         #int Signaloc_SetPhaseAngle(int nDeviceID, double dRefPhaseAngle);   
sl_GetPhaseAngle  = _sldll.Signaloc_GetPhaseAngle         #int Signaloc_GetPhaseAngle(int nDeviceID, double *dPhaseAngle);
sl_get_ranglexdc  = _sldll.Signaloc_Get_RAngXDC           #int Signaloc_Get_RAngXDC(int nDeviceID, double *dRMag, double *dAngle,double *dX, double *dY, double *dDC, double *dFrequency);
sl_det_volts_out  = _sldll.Signaloc_SetAnalogOut          #int Signaloc_SetAnalogOut(int nDeviceID, double dVOut);      
sl_set_gain       = _sldll.Signaloc_SetGain               #int Signaloc_SetGain(int nDeviceID, int nGainIndex);
sl_set_tc_filter  = _sldll.Signaloc_SetFilter             #int Signaloc_SetFilter(int nDeviceID, int nFilterIndex);
sl_GetErrorStr    = _sldll.Signaloc_GetErrorStr           #int Signaloc_GetErrorStr(int nErrorNum, char *szErrorStr);

#####################################################
#  Signaloc_Ver										#
#													#
# 	Loads a char with the current version number.	#
# 	Not available before 02/13/2013					#
#   											    #
#	Char version[256]								#
#													#
#####################################################
def signaloc_ver():
    sl_version.argtypes = [c_char_p]
    sl_version.restype  = c_void_p
    buf = create_string_buffer(256)
    sl_version(buf)
    return buf.value.decode("utf-8")
    
##############################################################################################
##  Signaloc_Init																			##
##																							##
##	Baud     = 115200																		##
##	parity   = 0;																			##
##	databits = 8;  																			##
##	stopbits = 1;  																			##
## 																							##
##	nComPortHLIA  = Com Port number															##
##  nDeviceID = The ID number used for support functions.									##
##																							##
##  Sets the input voltage to 2.5 V															##
##	Sets the Time Constant to  4ms															##
##	Sets the Reference Frequency to 1F														##
##																							##
##	Allow approximately 1 sec for the initalizeation to complete.							##
############################################################################################## 
def signaloc_init(comport):
    global device_id
    sl_init.argtypes = [c_long,ctypes.POINTER(ctypes.c_int)]
    sl_init.restype = c_int
    device_id = ctypes.c_long(2)
    print(comport)
    sl_init(comport,device_id)
    return (device_id.value)

##############################################################################################
##  Signaloc_COMClose																		##
##																							##
## 	Attempts to releases the comports for other devices.									##
## 																							##
##  nDeviceID - The ID number used for support functions.									## 
##																							##
##############################################################################################
def signaloc_close_com(device_id):
    sl_close_com.argtypes = [ctypes.c_long]
    sl_close_com.restype = ctypes.c_void_p
    return sl_close_com(device_id)
    
##############################################################################################
##  Unload the DLL                                                                          ##
## 																							##
##   Unload the DLL                                                                         ##
##																							##
##############################################################################################
def signaloc_unload(_sldll):
    if(_sldll):
        del(_sldll)
        status = 1
    else:
        status = 0
    return(status)

##############################################################################################
##  Signaloc_GetDC																			##
##																							##
##	This function returns the current DC.													##
##																							##
##   nDeviceID - The Device ID returned by Signaloc_Init								    ##
##																							##
##		dDC	- Holds the DC value.															##
##																							##
############################################################################################## 
def signaloc_dc(device_id):
    sl_get_dc.argtypes = [ctypes.c_long, ctypes.POINTER(ctypes.c_double)]
    sl_get_dc.restype = c_int
    this_dc = ctypes.c_double(25)
    sl_get_dc(device_id, this_dc)
    return (this_dc.value)
    
##############################################################################################
## Signaloc_Prepare																			##
##       																					##
## 	This command provides a single function to set individual settings						##
## 	of the Lock-In																			##
##																							##
## int Signaloc_Prepare(int nDeviceID, int nGainIndex, int nFilterIndex, int nREF);         ##
##  nDeviceID 0,1,2,....																	##
##																							##
##  nGainIndex = Set the Input Range (Gain) 												##
## ## nGainIndex																			##
## Commands:				 Upper Input Range												##
## 		0   	0 db		 	2.5 V														##
## 		1   	3 db		 	1.25 V														##
## 		2		6 db		 	0.625 V														##
## 		3   	9 db		 	0.3125 V													##
## 		4   	12db		 	0.1563 V													##
## 		5   	15db		 	0.0781 V													##
##																							##
##  nFilterIndex = Set the time constant for the filter										##
##  Commands:			Filter values are:	 												##
## 		0					TC of  4ms														##
## 		1					TC of 10ms														##
## 		2					TC of 18ms														##
## 		3					TC of 32ms														##
## 		4					TC of 64ms														##
## 		5					TC of 132ms														##
## 		6					TC of 260ms														##
## 		7					TC of 516ms														##
##																							##
##  nREF - 0 is 1F, 1 is 2F                                                                 ##
##  returns error code                                                                      ##
##############################################################################################
def signaloc_repare(device_id, gain_index, filter_index, ref):
    sl_prepare.argtypes = [ctypes.c_long, ctypes.c_long, ctypes.c_long, ctypes.c_long]
    sl_prepare.restype = c_int
    status = sl_prepare(device_id, gain_index, filter_index, ref)
    return(status)

##############################################################################################
## Signaloc_Calibration																		##
##       																					##
##  nDeviceID - The ID number nDeviceID 0,1,2,....								        	##
##																							##
## 	This command is used to send a self calibration request to the							##
## 	Lockin.	During calibration disconnects the Lock-In from the input signal and			##
##	performs a self calibration that takes approximately 400ms.								##
## 																							##
##############################################################################################
def signaloc_calibration(device_id):
    sl_calibration.argtypes = [ctypes.c_long]
    sl_calibration.restype = ctypes.c_long      #returns 0 - completed okay, rs232 error codes
    status = sl_calibration(device_id)
    return(status)

##############################################################################################
## Signaloc_SetREF																		    ##
##       																					##
## 	This command is used to set the reference frequency.									##
##																							##
## 	nDeviceID - The ID number used for support functions.									##
##	nREF - 0 is 1F, 1 is 2F																	##
## 																							##
##############################################################################################
def signaloc_set_ref(device_id, ref):
    sl_set_referance.argtypes = [ctypes.c_long, ctypes.c_long]
    sl_set_referance.restype = ctypes.c_long    #returns 0 - completed okay, rs232 error codes or ref error codes
    status = sl_set_referance(device_id, ref)
    return(status)

##############################################################################################
##	Signaloc_SetGain																		##
##																							##
## This function sets the gain of the input.												##
##																							##
## nDeviceID - The Device ID returned by Signaloc_Init										##
##																							##
## nGainIndex																				##
## Commands:				 Upper Input Range												##
## 		0   	0 db		 	2.5 V														##
## 		1   	3 db		 	1.25 V														##
## 		2		6 db		 	0.625 V														##
## 		3   	9 db		 	0.3125 V													##
## 		4   	12db		 	0.1563 V													##
## 		5   	15db		 	0.0781 V													##
##       																					##
##############################################################################################    
def signaloc_set_gain(device_id, gain_index):
    sl_set_gain.argtypes = [ctypes.c_long, ctypes.c_long]
    sl_set_gain.restype = ctypes.c_long         #returns 0 - completed okay, rs232 error codes or gain error codes
    status = sl_set_gain(device_id, gain_index)
    return(status)
    
##############################################################################################
## Signaloc_SetFilter																		##
## This function sets the Time Constant of the board.										##
##       																					##
## nDeviceID - The Device ID returned by Signaloc_Init										##
##																							##
##  Commands:			Filter values are:	 												##
## 		0					TC of  4ms														##
## 		1					TC of 10ms														##
## 		2					TC of 18ms														##
## 		3					TC of 32ms														##
## 		4					TC of 64ms														##
## 		5					TC of 132ms														##
## 		6					TC of 260ms														##
## 		7					TC of 516ms														##
## 																							##
############################################################################################## 
def signaloc_set_tc_filter(device_id, filter_index): 
    sl_set_tc_filter.argtypes = [ctypes.c_long, ctypes.c_long]
    sl_set_tc_filter.restype = ctypes.c_long         #returns 0 - completed okay, rs232 error codes or gain error codes
    status = sl_set_tc_filter(device_id, filter_index)
    return(status) 
    
##############################################################################################
## Signaloc_SetAutoPhase																	##
##       																					##
## 	nDeviceID - The ID number used for support functions.									##
##																							##
## 	Sets the current phase angle.															##
## 	Then Sets the phases y component value to zero.											##
##  																						##
##############################################################################################
def signaloc_SetAutoPhase(device_id):
    sl_SetAutoPhase.argtypes = [ctypes.c_long]
    sl_SetAutoPhase.restype = ctypes.c_long         #returns 0 - completed okay, rs232 error codes or voltsout error codes
    status = sl_SetAutoPhase(device_id)
    return(status)
    
##############################################################################################
## Signaloc_ClearAutoPhase																	##
##       																					##
## 	nDeviceID - The ID number used for support functions.									##
##																							##
## 	Clears the user settings and restores phase angle to the calibrated						##
## 	settings.																				##
############################################################################################## 
def signaloc_ClearAutoPhase(device_id):
    sl_ClearAutoPhase.argtypes = [ctypes.c_long]
    sl_ClearAutoPhase.restype = ctypes.c_long         #returns 0 - completed okay, rs232 error codes or voltsout error codes
    status = sl_ClearAutoPhase(device_id)
    return(status)
    
##############################################################################################
## Signaloc_SetPhaseAngle																	##
##       																					##
## 	Set the Phase Angle.  																	##
## 																							##
## 	nDeviceID - The Device ID returned by Signaloc_Init										##
##																							##
##  dRefPhaseAngle - The phase angle.														##
##############################################################################################
def signaloc_SetPhaseAngle(device_id, dRefPhaseAngle):
    sl_SetPhaseAngle.argtypes = [ctypes.c_long, ctypes.c_double]
    sl_SetPhaseAngle.restype = ctypes.c_long         #returns 0 - completed okay, rs232 error codes or voltsout error codes
    status = sl_SetPhaseAngle(device_id, dRefPhaseAngle)
    return(status)
    
##############################################################################################
## Signaloc_GetPhaseAngle																	##
##       																					##
## 	Get the Phase Angle																		##
## 																							##
## 	nDeviceID - The Device ID returned by Signaloc_Init										##
## 																							##
##  dRefPhaseAngle - Holds the current phase angle.											##
##############################################################################################
def signaloc_GetPhaseAngle(device_id):
    sl_GetPhaseAngle.argtypes = [ctypes.c_long, ctypes.POINTER(ctypes.c_double)]
    sl_GetPhaseAngle.restype = c_int
    this_angle = ctypes.c_double(25)
    sl_GetPhaseAngle(device_id, this_angle)
    return (this_angle.value)
    
##############################################################################################
## Signaloc_Get_RXDC_Values											  						##
##   																						##
##   nDeviceID - The Device ID returned by Signaloc_Init									##
##																							##
##		dRMag 	- is loaded with the Magnitude of the signal								##
##		dAngle	- is loaded with the phase of X and Y										##
##		dX		- is loaded with the X value of the magnitude								##
##		dY		- is loaded with the Y value of the magnitude								##
##		dDC		- is loaded with the DC value												##
##		dFrequency - is the 1F or 2F depending what the user requested.						##
##																							##
##    int Signaloc_Get_RAngXDC(int nDeviceID, double *dRMag, double *dAngle,                ## 
##						double *dX, double *dY, double *dDC, double *dFrequency);           ##
##																							##
############################################################################################## 
def signaloc_Get_RAngXDC(device_id):
    sl_get_ranglexdc.argtypes = [ctypes.c_long, ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double)]
    sl_get_ranglexdc.restype = c_int
    dRMag = ctypes.c_double(6)
    dAngle = ctypes.c_double(6)
    dX = ctypes.c_double(6)
    dY = ctypes.c_double(6)
    dDC = ctypes.c_double(6)
    dFrequency = ctypes.c_double(6)
    status = sl_get_ranglexdc(device_id, dRMag, dAngle,dX, dY, dDC, dFrequency)
    print(dRMag.value, dAngle.value,dX.value, dY.value, dDC.value, dFrequency.value)
    return(status)
    
##############################################################################################
## Signaloc_SetAnalogOut																	##
##       																					##
## 	nDeviceID - The Device ID returned by Signaloc_Init										##
##																							##
## 	dVOut - Set the Analog Out from	0.0 volts to 4.90 volts.  				 				##
## 																							##
##############################################################################################
def signaloc_set_volts_out(device_id,dc_volts):
    sl_det_volts_out.argtypes = [ctypes.c_long, ctypes.c_double]
    sl_det_volts_out.restype = ctypes.c_long         #returns 0 - completed okay, rs232 error codes or voltsout error codes
    status = sl_det_volts_out(device_id, dc_volts)
    return(status)
    







