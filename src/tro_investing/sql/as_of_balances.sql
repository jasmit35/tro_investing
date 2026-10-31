\o as_of_balances.out
\pset title 'Balances as of 01/31/2000'
\pset footer off

select account_name, security_name, sum(amount) as balance
from tro.invest_trans t, tro.securities s, tro.accounts a
where transaction_date <= '2000-01-31'
    and t.account_fk = a.account_id
    and t.security_fk = s.security_id
group by account_name, security_name
order by account_name, security_name
;

\o
