-- 25 Nov webinar nurture: nothing on Thu 19 Nov; emails start Fri 20 Nov 8am (Charlotte 19 Nov).
-- Steps 2-9 move to Fri 8am .. Mon 6pm (minutes before Wed 25 Nov 6pm). Step 10 (third 'close more sales' email) is switched off.
-- Steps 1, 11-14 unchanged. Each update only applies if the step still has its old timing.
begin;
update nurture_steps set delay_minutes = 7800, updated_at = now() where id = 'd6dbbe12-1c5c-416f-8fc8-495536b2f2fb' and step_order = 2 and delay_type = 'before_date' and delay_minutes = 9000; -- step 2 -> Fri 8am
update nurture_steps set delay_minutes = 7200, updated_at = now() where id = '39ac6091-e859-4fdf-aecb-3b19f0089977' and step_order = 3 and delay_type = 'before_date' and delay_minutes = 8640; -- step 3 -> Fri 6pm
update nurture_steps set delay_minutes = 6360, updated_at = now() where id = 'dccde115-0b10-4f88-b90c-db5450c5ab60' and step_order = 4 and delay_type = 'before_date' and delay_minutes = 7800; -- step 4 -> Sat 8am
update nurture_steps set delay_minutes = 5760, updated_at = now() where id = '6b7e6c8e-2ff0-4229-8933-b76318840dea' and step_order = 5 and delay_type = 'before_date' and delay_minutes = 7200; -- step 5 -> Sat 6pm
update nurture_steps set delay_minutes = 4860, updated_at = now() where id = '303b48d6-0f04-4410-9968-9843ee0d4599' and step_order = 6 and delay_type = 'before_date' and delay_minutes = 6360; -- step 6 -> Sun 9am
update nurture_steps set delay_minutes = 4320, updated_at = now() where id = 'e2ee833a-d806-4d56-a7fb-58ca27da94bd' and step_order = 7 and delay_type = 'before_date' and delay_minutes = 5760; -- step 7 -> Sun 6pm
update nurture_steps set delay_minutes = 3420, updated_at = now() where id = 'cfbc10ea-10b4-4dc8-9bb6-ebd9a6adca22' and step_order = 8 and delay_type = 'before_date' and delay_minutes = 4860; -- step 8 -> Mon 9am
update nurture_steps set delay_minutes = 2880, updated_at = now() where id = '8c5e3893-06bf-4b82-905f-d0d127d7f88b' and step_order = 9 and delay_type = 'before_date' and delay_minutes = 4320; -- step 9 -> Mon 6pm
update nurture_steps set active = false, updated_at = now() where id = '4511225f-60f7-46d5-acc2-686156eb4d9b' and step_order = 10; -- step 10 off
commit;
-- Check: steps 2-9 Fri 8am to Mon 6pm, step 10 active = false, step 11 Tue 8am.
select step_order, active, delay_minutes, (timestamp '2026-11-25 18:00' - make_interval(mins => delay_minutes)) as sends_uk, subject from nurture_steps where sequence_id = '9f7e5e13-0aca-422b-ad62-f5fceb25d3d9' order by step_order;
