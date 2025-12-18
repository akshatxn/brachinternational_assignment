def build_features(outcomes, gps, events, static):
    # 1. Convert to datetime
    outcomes['application_at'] = pd.to_datetime(outcomes['application_at'])
    gps['time_of_fix'] = pd.to_datetime(gps['time_of_fix'])
    events['timestamp'] = pd.to_datetime(events['timestamp'])

    # --- OPTIMIZED GPS FEATURES ---
    # Merge all GPS data with outcomes, then filter all at once
    gps_m = pd.merge(outcomes[['user_id', 'application_at']], gps, on='user_id')
    gps_m = gps_m[gps_m['time_of_fix'] < gps_m['application_at']]
    
    gps_agg = gps_m.groupby(['user_id', 'application_at']).agg(
        gps_count=('accuracy', 'count'),
        avg_speed=('land_speed', 'mean'),
        gps_accuracy_avg=('accuracy', 'mean')
    ).reset_index()

    # --- OPTIMIZED EVENT FEATURES ---
    events_m = pd.merge(outcomes[['user_id', 'application_at']], events, on='user_id')
    events_m = events_m[events_m['timestamp'] < events_m['application_at']]
    
    events_agg = events_m.groupby(['user_id', 'application_at']).agg(
        total_events=('timestamp', 'count'),
        unique_screens=('screen_name', 'nunique')
    ).reset_index()
    
    # Calculate wifi_ratio separately
    events_m['is_wifi'] = (events_m['network_type'] == 'wifi').astype(int)
    wifi_agg = events_m.groupby(['user_id', 'application_at'])['is_wifi'].mean().reset_index()
    wifi_agg.columns = ['user_id', 'application_at', 'wifi_ratio']
    
    events_agg = pd.merge(events_agg, wifi_agg, on=['user_id', 'application_at'])

    # --- COMBINE EVERYTHING ---
    # Use left joins to keep all users from the 'outcomes' table
    final_df = outcomes[['user_id', 'application_at']].copy()
    final_df = final_df.merge(gps_agg, on=['user_id', 'application_at'], how='left')
    final_df = final_df.merge(events_agg, on=['user_id', 'application_at'], how='left')
    final_df = final_df.merge(static, on='user_id', how='left')

    # Fill zeros for users who had no GPS/Events before application
    return final_df.fillna(0)