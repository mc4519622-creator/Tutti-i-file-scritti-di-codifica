import java.util.ArrayList;
import java.util.List;
import java.lang.StringBuilder;
public class Item {
    private int value;
    private Centroid centroid;
    public List<Double> distance;
    private List<Centroid> allCentroids;

    public Item(int value, Centroid centroid, List<Centroid> allCentroids) {
        this.value = value;
        this.centroid = centroid;
        this.distance = new ArrayList<Double>();
        this.allCentroids = allCentroids;
    }

    @Override
    public String toString() {
        StringBuilder sb = new StringBuilder();
        sb.append(getValue());
        return sb.toString();
    }

    public Item(int value){
        this.value = value;
    }

    public int getValue() {
        return value;
    }

    public void setValue(int value) {
        this.value = value;
    }

    public Centroid setCentroid(Centroid centroid) {
        this.centroid = centroid;
        return this.centroid;
    }

    public Centroid getCentroid() {
        return centroid;
    }

    public void setDistance(double distanceVal) {
        this.distance.add(distanceVal);
    }

    public List<Double> getDistance(Centroid centroid) {
        this.distance.add(Math.sqrt(this.getValue() * this.getValue() - centroid.getBaricentro() * centroid.getBaricentro()));
        return this.distance;
    }

    public int getIDXMinDistance(List<Double> distance) {
        double minDistance = Double.MAX_VALUE;
        int idx = 0;
        for (int i = 0; i < distance.size(); i++) {
            if (distance.get(i) < minDistance) {
                minDistance = distance.get(i);
                idx = i;
            }
        }
        return idx;
    }
    public double getValueMinDistance(List<Double> distance) {
        return distance.get(getIDXMinDistance(distance));
    }

    public Centroid getCentroidMinDistance(List<Double> distance) {
        return allCentroids.get(getIDXMinDistance(distance));
    }
    public Centroid setCentroidMinDistance(Centroid centroid){
        return setCentroid(allCentroids.get(getIDXMinDistance(distance)));
    }
}