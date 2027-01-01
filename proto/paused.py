"""Sources that no scheduled job may read for now. Take a line out to switch that source back on; rows already stored stay.
seeclickfix: paused 1 Jan 2027 on Mo's word, until SeeClickFix gives permission (dev.seeclickfix.com asks anyone who takes more than occasional queries to contact them first)."""
PAUSED = {'seeclickfix': 'paused 2027-01-01 until SeeClickFix gives permission'}
