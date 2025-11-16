
sample_costs = {
	# Don't think I can copy permanent link to todays values
	# Below goes to where I found it
	# https://www.fortum.com/se/el/elpriser/spotpriser?utm_term=spotpris&utm_campaign=&utm_source=google&utm_medium=cpc&hsa_acc=7472333571&hsa_cam=22715612620&hsa_grp=186664359732&hsa_ad=760312401792&hsa_src=g&hsa_tgt=kwd-2046137659&hsa_kw=spotpris&hsa_mt=p&hsa_net=adwords&hsa_ver=3&gad_source=1&gad_campaignid=22715612620&gbraid=0AAAAADuo58nTt9YhXs90tY8-XVL8sNxLs&gclid=Cj0KCQiAiebIBhDmARIsAE8PGNLEj7nbKm8K2dNQHehbVkrrG-SPyYnMHfxGl-SYVafGsdqXkt30060aAl-tEALw_wcB
	'todays_high': 116,
	'todays_low': 32,
	# https://www.elbruk.se/elmarknad-statistik-fakta
	'highest_SE3_monthly_average_ever': 269,  # december 2022
	'highest_hour_ever_in_sweden': 851,
	# Again, doesn't like straight to numbers.
	# Clicked around, checking the monthly averages for the different years
	# https://www.fortum.com/se/el/elpriser/spotpriser?utm_term=spotpris&utm_campaign=&utm_source=google&utm_medium=cpc&hsa_acc=7472333571&hsa_cam=22715612620&hsa_grp=186664359732&hsa_ad=760312401792&hsa_src=g&hsa_tgt=kwd-2046137659&hsa_kw=spotpris&hsa_mt=p&hsa_net=adwords&hsa_ver=3&gad_source=1&gad_campaignid=22715612620&gbraid=0AAAAADuo58nTt9YhXs90tY8-XVL8sNxLs&gclid=Cj0KCQiAiebIBhDmARIsAE8PGNLEj7nbKm8K2dNQHehbVkrrG-SPyYnMHfxGl-SYVafGsdqXkt30060aAl-tEALw_wcB
	'highest_SE3_monthly_average_since_2023': 92.6
	}




def apply_addons(cost):
	# https://www.fortum.com/se/el/radgivning/elmarknaden/forsta-din-elkostnad
	# Interpreted "några" as 3
	net_charge_per_kWh = 3

	# https://www.vattenfalleldistribution.se/abonnemang-och-avgifter/avtal-och-avgifter/energiskatt/
	energy_tax = 43.9

	# Fees are collected by government agencies, but they are
	# per connection point and not per energy used, so does not
	# affect this calculation
	# https://www.elsakerhetsverket.se/om-oss/avgifter/

	# Moms is added to sum total of electricity bill
	# https://www.fortum.com/se/el/radgivning/elmarknaden/forsta-din-elkostnad
	moms_factor = 1.25

	cost_with_addons = (cost + net_charge_per_kWh + energy_tax) * moms_factor

	return cost_with_addons



heater_consumption = 0.4  # kilo Watt
# kWh
lengths_of_run = {
	'running_a_day': heater_consumption * 24,
	'running_a_month': heater_consumption * 24 * 30
}

öre_to_krona_factor = 0.01  # sek / öre

scenarios = {}
for length_of_run, energy_consumption in lengths_of_run.items():
	for cost_name, cost in sample_costs.items():
		unique_tag = f'{length_of_run}__{cost_name}'
		scenarios[unique_tag] = {
			'length_of_run': length_of_run,
			'cost_name': cost_name,
			'cost': (
				apply_addons(cost) * 
				öre_to_krona_factor *
				energy_consumption
				),
			}

import pandas as pd
df = pd.DataFrame.from_dict(scenarios, orient = 'index')
print(df)


