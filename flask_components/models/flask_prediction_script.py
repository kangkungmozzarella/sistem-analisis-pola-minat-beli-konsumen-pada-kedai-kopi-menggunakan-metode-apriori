
# Flask Prediction Script
# Import this in your Flask app

import pandas as pd
import pickle

def load_prediction_system():
    """Load the prediction system for Flask"""
    with open('flask_components/models/flask_prediction_system.pkl', 'rb') as f:
        return pickle.load(f)

def predict_for_flask(basket, system_data):
    """Simple prediction function for Flask"""
    recommendations = []
    current_items = set(basket)

    # Check association rules
    if 'rules_data' in system_data and len(system_data['rules_data']) > 0:
        rules_data = system_data['rules_data']

        for idx, rule in rules_data.iterrows():
            antecedent = set(rule['antecedents'])
            consequent = set(rule['consequents'])

            if (antecedent.issubset(current_items) and 
                rule['confidence'] >= 0.1 and
                not consequent.issubset(current_items)):

                recommendations.append({
                    'products': list(consequent),
                    'confidence': float(rule['confidence']),
                    'lift': float(rule['lift']),
                    'method': 'association_rules'
                })

    # Check frequent itemsets
    if 'frequent_itemsets_data' in system_data and len(system_data['frequent_itemsets_data']) > 0:
        itemsets_data = system_data['frequent_itemsets_data']

        for idx, itemset_row in itemsets_data.iterrows():
            itemset = set(itemset_row['itemsets'])

            if (current_items.issubset(itemset) and 
                len(itemset) > len(current_items) and
                itemset_row['support'] >= 0.02):

                missing_items = itemset - current_items
                recommendations.append({
                    'products': list(missing_items),
                    'support': float(itemset_row['support']),
                    'method': 'frequent_itemsets'
                })

    return recommendations

# Example usage:
# system = load_prediction_system()
# recommendations = predict_for_flask(['Americano'], system)
