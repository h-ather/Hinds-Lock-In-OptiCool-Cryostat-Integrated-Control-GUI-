#ifndef DUAL_SIGNALOCDLL_H
#define DUAL_SIGNALOCDLL_H

#define HLIA_EVENT_CHAR		13	// Wait for a '\r' to terminate a response
#define HLIA_ERROR				-60101
#define HLIA_TC_PARAM_ERROR		-60201 
#define HLIA_GAIN_PARAM_ERROR	-60301
#define HLIA_GAIN_RANGE_ERROR	-60316   
#define HLIA_REF_PARAM_ERROR	-60401
#define HLIA_POLL_PARAM_ERROR	-60501
#define HLIA_PHASE_PARAM_ERROR	-60601 
#define HLIA_PHASE_TIMEOUT		-60603 
#define HLIA_AO_PARAM_ERROR		-60701 




//////////////////////////////////////////////////////////////////////////////////////
//  Signaloc_Ver																	//		
//																					//
// 	Loads a char with the current version number.									//
// 	Not available before 02/13/2013													//
//   																				//
//	Char version[256]																//
//																					//
//////////////////////////////////////////////////////////////////////////////////////  
void  DLLEXPORT DLLSTDCALL Signaloc_Ver (char *version);


//////////////////////////////////////////////////////////////////////////////////////////////
//  Signaloc_Init																			//		
//																							//
//	Baud     = 115200																		//
//	parity   = 0;																			//
//	databits = 8;  																			//
//	stopbits = 1;  																			//
// 																							//
//	nComPortHLIA  = Com Port number															//
//  nDeviceID = The ID number used for support functions.									//
//																							//
//  Sets the input voltage to 2.5 V															//    
//	Sets the Time Constant to  4ms															//
//	Sets the Reference Frequency to 1F														//
//																							//
//	Allow approximately 1 sec for the initalizeation to complete.							//
//////////////////////////////////////////////////////////////////////////////////////////////  
int  DLLEXPORT DLLSTDCALL Signaloc_Init (int nComPortHLIA,int *nDeviceID);

//////////////////////////////////////////////////////////////////////////////////////////////
//  Signaloc_COMClose																			//		
//																							//
// 	Attempts to releases the comports for other devices.									//
// 																							//
//  nDeviceID - The ID number used for support functions.									// 
//																							//
////////////////////////////////////////////////////////////////////////////////////////////// 
void DLLEXPORT DLLSTDCALL Signaloc_Close (int nDeviceID);


//////////////////////////////////////////////////////////////////////////////////////////////
// Signaloc_Prepare																				//
//       																					//
// 	This command provides a single function to set individual settings						// 																	//
// 	of the Lock-In																			//
//																							//
//  nDeviceID 0,1,2,....																	//
//  nGainIndex = Set the Input Range (Gain) 												//
//  nFilterIndex = Set the time constant for the filter										//
//																							//
////////////////////////////////////////////////////////////////////////////////////////////// 
int DLLEXPORT DLLSTDCALL Signaloc_Prepare(int nDeviceID, int nGainIndex, int nFilterIndex, int nREF);


//////////////////////////////////////////////////////////////////////////////////////////////
// Signaloc_Calibration																			//
//       																					//
//  nDeviceID - The ID number used for support functions.									//
//																							//
// 	This command is used to send a self calibration request to the							//
// 	Lockin.	During calibration disconnects the Lock-In from the input signal and			// 
//	performs a self calibration that takes approximately 400ms.								//
// 																							// 
//  This can be done on every call to the exicor offsets									//
//////////////////////////////////////////////////////////////////////////////////////////////
int DLLEXPORT DLLSTDCALL Signaloc_Calibration(int nDeviceID);

//////////////////////////////////////////////////////////////////////////////////////////////
// Signaloc_SetREF																				//
//       																					//
// 	This command is used to set the reference frequency.									//
//																							//
// 	nDeviceID - The ID number used for support functions.									//  																						//
//	nREF - 0 is 1F, 1 is 2F																	//
// 																							// 
////////////////////////////////////////////////////////////////////////////////////////////// 
int DLLEXPORT DLLSTDCALL Signaloc_SetREF(int nDeviceID, int nREF);

//////////////////////////////////////////////////////////////////////////////////////////////
// Signaloc_SetAutoPhase																		//
//       																					//
// 	nDeviceID - The ID number used for support functions.									//
//																							//
// 	Sets the current phase angle.															// 
// 	Then Sets the phases y component value to zero.											//
//  																						//
//////////////////////////////////////////////////////////////////////////////////////////////
int DLLEXPORT DLLSTDCALL Signaloc_SetAutoPhase(int nDeviceID);

//////////////////////////////////////////////////////////////////////////////////////////////
// Signaloc_ClearAutoPhase																		//
//       																					//
// 	nDeviceID - The ID number used for support functions.									//  
//																							// 
// 	Clears the user settings and restores phase angle to the calibrated						//
// 	settings.																				// 
////////////////////////////////////////////////////////////////////////////////////////////// 
int DLLEXPORT DLLSTDCALL Signaloc_ClearAutoPhase(int nDeviceID);

//////////////////////////////////////////////////////////////////////////////////////////////
// Signaloc_SetPhaseAngle																		//
//       																					//
// 	Set the Phase Angle.  																	//
// 																							//
// 	nDeviceID - The Device ID returned by Signaloc_Init											//     
//																							//
//  dRefPhaseAngle - The phase angle.														//				
//////////////////////////////////////////////////////////////////////////////////////////////
int DLLEXPORT DLLSTDCALL Signaloc_SetPhaseAngle(int nDeviceID, double dRefPhaseAngle);   

//////////////////////////////////////////////////////////////////////////////////////////////
// Signaloc_GetPhaseAngle																		//
//       																					//
// 	Get the Phase Angle																		//
// 																							//
// 	nDeviceID - The Device ID returned by Signaloc_Init											//
// 																							//
//  dRefPhaseAngle - Holds the current phase angle.											//		
////////////////////////////////////////////////////////////////////////////////////////////// 
int DLLEXPORT DLLSTDCALL Signaloc_GetPhaseAngle(int nDeviceID, double *dPhaseAngle);

//////////////////////////////////////////////////////////////////////////////////////////////
//  Signaloc_GetDC																				//		
//																							//
//	This function returns the current DC.													//
//																							//
//   nDeviceID - The Device ID returned by Signaloc_Init										//  
//																							//
//		dDC	- Holds the DC value.															//
//																							//
////////////////////////////////////////////////////////////////////////////////////////////// 
int DLLEXPORT DLLSTDCALL Signaloc_GetDC (int nDeviceID, double *dDC);

//////////////////////////////////////////////////////////////////////////////////////////////  
// Signaloc_Get_RXDC_Values											  						//
//   																						//
//   nDeviceID - The Device ID returned by Signaloc_Init									//
//																							//
//		dRMag 	- is loaded with the Magnitude of the signal								//
//		dAngle	- is loaded with the phase of X and Y										//
//		dX		- is loaded with the X value of the magnitude								//
//		dY		- is loaded with the Y value of the magnitude								//
//		dDC		- is loaded with the DC value												//
//		dFrequency - is the 1F or 2F depending what the user requested.						//
//																							//
//																							//
////////////////////////////////////////////////////////////////////////////////////////////// 
int DLLEXPORT DLLSTDCALL Signaloc_Get_RAngXDC(int nDeviceID, double *dRMag, double *dAngle, 
						double *dX, double *dY, double *dDC, double *dFrequency);

//////////////////////////////////////////////////////////////////////////////////////////////
// Signaloc_SetAnalogOut																		//
//       																					//
// 	nDeviceID - The Device ID returned by Signaloc_Init											//
//																							//
// 	dVOut - Set the Analog Out from	0.0 volts to 4.90 volts.  				 				//
// 																							// 
////////////////////////////////////////////////////////////////////////////////////////////// 
int DLLEXPORT DLLSTDCALL Signaloc_SetAnalogOut(int nDeviceID, double dVOut);      

//////////////////////////////////////////////////////////////////////////////////////////////
//	Signaloc_SetGain																		//
//																							//
// This function sets the gain of the input.												//   
//																							//
// nDeviceID - The Device ID returned by Signaloc_Init										//
//																							//
																							//
// nGainIndex																				//
// Commands:				 Upper Input Range												//
// 		0   	0 db		 	2.5 V														//
// 		1   	3 db		 	1.25 V														//
// 		2		6 db		 	0.625 V														//
// 		3   	9 db		 	0.3125 V													//
// 		4   	12db		 	0.1563 V													//
// 		5   	15db		 	0.0781 V													//
//       																					//
//////////////////////////////////////////////////////////////////////////////////////////////
int DLLEXPORT DLLSTDCALL Signaloc_SetGain(int nDeviceID, int nGainIndex);

//////////////////////////////////////////////////////////////////////////////////////////////
// Signaloc_SetFilter																		//
// This function sets the Time Constant of the board.										//
//       																					//
// nDeviceID - The Device ID returned by Signaloc_Init										// 
//																							//
//  Commands:			Filter values are:	 												//
// 		0					TC of  4ms														//
// 		1					TC of 10ms														//    
// 		2					TC of 18ms														//    
// 		3					TC of 32ms														//    
// 		4					TC of 64ms														//    
// 		5					TC of 132ms														//
// 		6					TC of 260ms														// 
// 		7					TC of 516ms														// 
// 																							//
////////////////////////////////////////////////////////////////////////////////////////////// 
int DLLEXPORT DLLSTDCALL Signaloc_SetFilter(int nDeviceID, int nFilterIndex);

//////////////////////////////////////////////////////////////////////////////////////////////
//  Signaloc_GetErrorStr																	//
//																							//
// This function gets Error string to the related error number.								//
//       																					//
// returns 0 = valid error number, -1 = wrong number										//
// 																							//
////////////////////////////////////////////////////////////////////////////////////////////// 
int DLLEXPORT DLLSTDCALL Signaloc_GetErrorStr(int nErrorNum, char *szErrorStr);


#endif // #ifndef DUAL_SIGNALOCDLL_H 
