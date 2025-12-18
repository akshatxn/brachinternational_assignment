# features.py
import pandas as pd
import numpy as np

def build_feature_set(outcomes_df, gps_df, events_df, static_features_df):
    """
    Ensures point-in-time features by only using data prior to application_at.
    """
    # Pre-processing
    outcomes_df['application_at'] = pd.to_datetime(outcomes_df['application_at'])
    gps_df['time_of_fix'] = pd.to_datetime(gps_df['time_of_fix'])
    events_df['timestamp'] = pd.to_datetime(events_df['timestamp'])
    
    feature_rows = []
    
    for _, row in outcomes_df.iterrows():
        uid = row['user_id']
        app_time = row['application_at']
        
        # Filter for point-in-time logic
        u_gps = gps_df[(gps_df['user_id'] == uid) & (gps_df['time_of_fix'] < app_time)]
        u_events = events_df[(events_df['user_id'] == uid) & (events_df['timestamp'] < app_time)]
        u_static = static_features_df[static_features_df['user_id'] == uid]
        
        # Feature Construction
        feats = {
            'user_id': uid,
            'application_at': app_time,
            'gps_pings': len(u_gps),
            'avg_speed': u_gps['land_speed'].mean() if not u_gps.empty else 0,
            'avg_accuracy': u_gps['accuracy'].replace(0, np.nan).mean() if not u_gps.empty else 0,
            'event_count': len(u_events),
            'wifi_ratio': (u_events['network_type'] == 'wifi').mean() if not u_events.empty else 0
        }
        
        # Include masked features 1-10
        if not u_static.empty:
            for i in range(1, 11):
                feats[f'feature_{i}'] = u_static.iloc[0][f'feature_{i}']
        else:
            for i in range(1, 11): feats[f'feature_{i}'] = np.nan

        feature_rows.append(feats)
        
    return pd.DataFrame(feature_rows)