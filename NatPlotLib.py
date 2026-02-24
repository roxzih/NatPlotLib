import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit
# Enable Latex
fs, ls = 23,27
figsz = (9,5)
plt.rc('font', family='serif')
plt.rc('text', usetex=True)
plt.rcParams.update({'font.size': fs})
from mpl_toolkits.axes_grid1 import make_axes_locatable

def gaussian_profile(x, exp_val, var, amp, c):
    return c+amp*np.exp(-0.5*((x-exp_val)**2)/(var**2))

def plot_formal(ax,xdata, ydata, title='titulo', axeslabel=['x','y'],**plt_kargs):
    """plot_formal(ax,xdata, ydata, title='titulo', axeslabel=['x','y'],**plt_kargs): generates a plot of xdata and ydata, with title and axeslabel[0] for xlabel and axeslabel[1] for ylabel"""
    ax.plot(xdata, ydata, **plt_kargs)
    ax.set_title(title)
    ax.set_xlabel(axeslabel[0])
    ax.set_xlabel(axeslabel[1])
    return ax

def matrix_plot(img1,ax,colors='hot',**plt_kargs):
    """matrix_plot(img1,ax,colors='hot',**plt_kargs): returns a imshow plot of img1 with origin lower, aspect 1. for the axis and the a colors palet as cmap"""
    ax.set_aspect(1.)
    #Se grafica la imagen seleccionada. Los valores vmin y vmax afecta la coloración del gráfico
    im_abs = ax.imshow(img1, aspect='auto', cmap=colors,origin='lower')
    return ax

def adding_profiles(image, ax_img, function=np.trapz):
    """adding_profiles(image, ax_img, function=np.trapz):
    1.- Uses the 'function' to calculate the integral of the 'image' in each axis.
    2.- Adds the plots to the previously generated imshow graph.
    """    
    # make some labels invisible
    ax_img.xaxis.set_tick_params(labelbottom=False)
    ax_img.yaxis.set_tick_params(labelleft=False)
    divider = make_axes_locatable(ax_img)  
    ax_x, ax_y = divider.append_axes("bottom", 1.3, pad=0.0, sharex=ax_img), divider.append_axes("left", 1.3, pad=0.0, sharey=ax_img)
    # X-AXIS
    prof_abs_x, = ax_x.plot(pixeles[0], function(image, axis=0), 'r',linewidth = 1)
    # Y-AXIS
    ax_y.xaxis.tick_top()
    prof_abs_y, = ax_y.plot(function(image,axis=1), pixeles[1], 'r',linewidth = 1)
    
def adding_profiles_gaussian(image, ax_img, P0,function_fit=gaussian_profile, function=np.trapz,xaxis='x', yaxis='y'): 
    """adding_profiles_gaussian(image, ax_img, P0,function_fit=gaussian_profile, function=np.trapz,xaxis='x', yaxis='y'):
    1.- Uses the 'function' to calculate the integral of the 'image' in each axis.
    2.- Makes a fit of the integrated profile of the image in each axis with the 'function_fit'.
    3.- Adds the plots to the previously generated imshow graph.
    """
    pixeles = [np.arange(0,image.shape[i],1) for i in [0,1]]
    
    # Principal axis properties
    ax_img.xaxis.set_tick_params(labelbottom=False)
    ax_img.yaxis.set_tick_params(labelleft=False)
    divider = make_axes_locatable(ax_img)
    # Adding the secondary axis
    ax_x, ax_y = divider.append_axes("bottom", 1.3, pad=0.0, sharex=ax_img), divider.append_axes("left", 1.5, pad=0.0, sharey=ax_img)

    #Profile generation and fit
    profile = [function(image, axis=1),function(image,axis=0)]
    POPT, PCOV = np.zeros((2,len(P0[0]))), np.zeros((2,len(P0[1]),len(P0[1])))

    for i in [0,1]:
       POPT[i], PCOV[i] = curve_fit(function_fit, pixeles[i], profile[i], p0=P0[i])
    profile_fit = [function_fit(pixeles[i],*POPT[i]) for i in [0,1]]
    # X-AXIS 
    prof_abs_x, = ax_x.plot(pixeles[1], profile[1], 'r',linewidth = 1)
    ax_x.plot(pixeles[1], profile_fit[1], 'k',ls='dashed',linewidth = 1)
    # Y-AXIS
    ax_y.xaxis.tick_top()
    prof_abs_y, = ax_y.plot(profile[0], pixeles[0], 'r',linewidth = 1)
    ax_y.plot(profile_fit[0], pixeles[0], 'k',ls='dashed',linewidth = 1)

    #labels
    ax_x.set_xlabel(xaxis)
    ax_y.set_ylabel(yaxis)
    return POPT, PCOV

def adding_profiles_gaussian_profile(image, ax_img, P0,function_fit=gaussian_profile, function=np.trapz,xaxis='x', yaxis='y'): 
    pixeles = [np.arange(0,image.shape[i],1) for i in [0,1]]
    
    # Principal axis properties
    ax_img.grid()
    ax_img.set_aspect(1.)
    ax_img.xaxis.set_tick_params(labelbottom=False)
    ax_img.yaxis.set_tick_params(labelleft=False)
    divider = make_axes_locatable(ax_img)
    # Adding the secondary axis
    ax_x, ax_y = divider.append_axes("bottom", 1.3, pad=0.0, sharex=ax_img), divider.append_axes("left", 1.5, pad=0.0, sharey=ax_img)

    #Profile generation and fit
    profile = [function(image, axis=1),function(image,axis=0)]
    POPT, PCOV = np.zeros((2,len(P0[0]))), np.zeros((2,len(P0[1]),len(P0[1])))

    for i in [0,1]:
       POPT[i], PCOV[i] = curve_fit(function_fit, pixeles[i], profile[i], p0=P0[i])
    profile_fit = [function_fit(pixeles[i],*POPT[i]) for i in [0,1]]
    # X-AXIS 
    prof_abs_x, = ax_x.plot(pixeles[1], profile[1], 'r',linewidth = 1)
    ax_x.plot(pixeles[1], profile_fit[1], 'k',ls='dashed',linewidth = 1)
    # Y-AXIS
    ax_y.xaxis.tick_top()
    prof_abs_y, = ax_y.plot(profile[0], pixeles[0], 'r',linewidth = 1)
    ax_y.plot(profile_fit[0], pixeles[0], 'k',ls='dashed',linewidth = 1)

    # GRID FOR AXIS
    ax_x.grid()
    ##ax_x.set_xlim(-0.01, image.shape[1])
    ax_y.grid()
    ##ax_y.set_xlim(-0.01, image.shape[0])
        #Horizontal axis
    ax_x.set_ylim(-0.03, 0.065)
    ax_x.set_yticks(np.arange(-0.03,0.065,0.015))
        #Vertical axis
    ax_y.set_xlim(-0.02, 0.3)
    ax_y.set_xticks(np.arange(-0.1,0.3,0.1))
    
    #labels
    ax_x.set_xlabel(xaxis)
    ax_y.set_ylabel(yaxis)
    return POPT, PCOV, profile