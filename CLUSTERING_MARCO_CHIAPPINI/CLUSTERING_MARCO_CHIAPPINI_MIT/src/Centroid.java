import java.util.ArrayList;
import java.util.List;

public class Centroid {
    public List<Item> items;
    public double baricentro;
    public List<Double> distances;

    public Centroid(Item item) {
        this.items = new ArrayList<>();
        this.items.add(item);
        this.calculateDistance(items);
        this.baricentro = setCentroid(items);
        this.distances = new ArrayList<Double>();
    }

    public Centroid(List<Item> items, double baricentro) {
        this.items = items;
        this.baricentro = baricentro;
        this.distances = new ArrayList<Double>();
    }

    @Override
    public String toString() {
        StringBuilder sb = new StringBuilder();
        sb.append(items.toString());
        return sb.toString();
    }
    public double setCentroid(List<Item>items){
        double sum = 0.0;
        for(Item i :items){
            sum += i.getValue();;
        }
        double average = sum/items.size();
        this.baricentro = average;
        return average;
    }

    public double getBaricentro() {
        return baricentro;
    }

    public List<Double> calculateDistance(List<Item>items){
        double sum = 0.0;
        this.distances = new ArrayList<Double>();
        for(Item i :items){
            this.distances.add(Math.sqrt(i.getValue()*i.getValue() - baricentro*baricentro));

        }
        return this.distances;
    }
}


