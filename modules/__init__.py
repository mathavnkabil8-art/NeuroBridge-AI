"""
NeuroBridge AI — Application Modules Package
Contains presentation and interactive modules for the 6 platform views.
"""

from modules.neuron_explorer import render_neuron_explorer
from modules.action_potential import render_action_potential_simulator
from modules.refractory_period import render_refractory_period_simulator
from modules.artificial_neuron import render_artificial_neuron_comparison
from modules.experiment_studio import render_experiment_studio
from modules.results_dashboard import render_results_dashboard

__all__ = [
    "render_neuron_explorer",
    "render_action_potential_simulator",
    "render_refractory_period_simulator",
    "render_artificial_neuron_comparison",
    "render_experiment_studio",
    "render_results_dashboard",
]
